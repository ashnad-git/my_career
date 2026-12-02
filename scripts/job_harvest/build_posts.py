#!/usr/bin/env python3
"""Process LinkedIn hiring posts -> cleaned records + DM/email drafts -> HIRING_POSTS.md.

Input:  scratchpad/jobpipe/linkedin_posts.json
Output: HIRING_POSTS.md (append mode, like NETWORKING.md)

JSON schema (one object per post):
  poster_name      str   — display name on LinkedIn
  poster_headline  str   — e.g. "Head of FP&A | Majid Al Futtaim"
  poster_url       str   — linkedin.com/in/... profile URL
  post_text        str   — full visible post text
  post_url         str   — linkedin.com/feed/update/... or activity URL
  date_label       str   — "1d", "3d", "1w", "1mo" etc. from LinkedIn
  emails_in_post   list  — emails extracted from post text (may be empty)
  has_dm_cta       bool  — post explicitly says "DM me" / "message me"
  likes            int   — reaction count (0 if unknown)
  comments         int   — comment count (0 if unknown)
  search_query     str   — which query surfaced this post
"""
import json, re, os, datetime

ROOT = "/Users/ashnad/my_career"
# POSTS_SRC / POSTS_OUT env vars let tests run against scratch files without touching the real log
SRC  = os.environ.get("POSTS_SRC", os.path.join(ROOT, "scratchpad/jobpipe/linkedin_posts.json"))
OUT  = os.environ.get("POSTS_OUT", os.path.join(ROOT, "HIRING_POSTS.md"))
TODAY = datetime.date.today().isoformat()

EMAIL_RE = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}')
JUNK_EMAIL = re.compile(r'example|noreply|no-reply|test@|sentry|wix|yourdomain', re.I)

# --- seniority filter ---
# Only surface posts from people who can hire or refer, not peers.
# Includes agency recruiters and owners/founders: small UAE firms often hire via a founder's post.
KEEP_SENIORITY = re.compile(
    r'\b(cfo|chief financial|finance director|fp&a director|head of fp&a|head of finance|'
    r'vp finance|vice president finance|finance manager|fp&a manager|financial planning manager|'
    r'commercial finance manager|financial controller|controller|group finance|'
    r'head of accounts|chief accountant|accounts manager|finance lead|'
    r'hr |human resources|talent acquisition|recruiter|recruitment|headhunter|hiring manager|'
    r'hiring for|talent partner|people partner|managing consultant|principal consultant|'
    r'senior consultant|managing director|md\b|ceo|founder|co-founder|owner|general manager|'
    r'director of finance|finance business partner|senior finance manager)\b',
    re.I
)
PEER_FILTER = re.compile(
    r'\b(financial analyst|fp&a analyst|senior analyst|finance analyst|'
    r'accountant|senior accountant|associate|intern|trainee|graduate|'
    r'executive\s+\-|executive\s+at\b)\b',
    re.I
)

# --- post relevance ---
# Track A: FP&A / Financial Analyst (primary)
ROLE_FPA = re.compile(
    r'\b(fp&a|financial planning|financial analyst|finance analyst|'
    r'budgeting|forecasting|management reporting|financial reporting|'
    r'commercial finance|business partnering|variance analysis|'
    r'planning and analysis|planning & analysis|cost analyst|'
    r'budget analyst|financial modelling|financial modeling)\b',
    re.I
)
# Track B: accountant fallback (Accountant family, Finance Officer, Accounts Executive)
# Junior/assistant/AP-AR clerical roles are NOT matched on purpose (see is_clerical below).
ROLE_ACCT = re.compile(
    r'\b(accountant|senior accountant|management accountant|cost accountant|'
    r'general accountant|financial accountant|reporting accountant|gl accountant|'
    r'general ledger|finance officer|accounts executive|accounts manager|'
    r'chief accountant|month[- ]end close)\b',
    re.I
)
ROLE_KW = re.compile(ROLE_FPA.pattern + "|" + ROLE_ACCT.pattern, re.I)
# Clerical / below-floor accountant posts we do not chase (5k AED floor, Track B rules)
CLERICAL_RE = re.compile(
    r'\b(junior accountant|assistant accountant|accounts assistant|accounting assistant|'
    r'accounts payable|accounts receivable|\bap\b|\bar\b|cashier|data entry|bookkeeper|'
    r'admin[- ]cum|pa[- ]cum|receptionist)\b',
    re.I
)
HIRING_KW = re.compile(
    r'\b(hiring|we.re hiring|looking for|seeking|open role|open position|'
    r'join (?:us|our team|the team)|send (?:your |me )?(?:cv|resume)|'
    r'dm me|message me|reach out|apply|opportunity|vacancy|vacancies|'
    r'feel free to (?:send|reach|dm)|drop (?:your|me)|cv submissions?|'
    r'(?:submit|share|email|send) (?:your )?(?:updated )?(?:cv|resume))\b',
    re.I
)

UAE_KW = re.compile(r'\b(uae|dubai|abu dhabi|sharjah|difc|adgm|ajman|ras al khaimah)\b', re.I)
# Geography rule (2026-12-02): Dubai only; Abu Dhabi = low priority; other emirates skipped
DUBAI_KW = re.compile(r'\b(dubai|difc|jebel ali|jafza|business bay|deira|al barsha|dubai marina|jlt|dmcc|al quoz|dubai south|silicon oasis|dip|motor city|downtown)\b', re.I)
ABU_DHABI_KW = re.compile(r'\b(abu dhabi|adgm|al ain|mussafah|khalifa city)\b', re.I)
OTHER_EMIRATE_KW = re.compile(r'\b(sharjah|ajman|ras al khaimah|rak|fujairah|umm al quwain|uaq)\b', re.I)

MAX_AGE_DAYS = 35   # past-month searches only; drop anything older


def post_track(p):
    """FP&A (Track A), ACCOUNTANT (Track B), or BOTH, from the post text."""
    txt = p.get("post_text", "")
    fpa = bool(ROLE_FPA.search(txt))
    acct = bool(ROLE_ACCT.search(txt))
    if fpa and acct:
        return "BOTH"
    return "FP&A" if fpa else "ACCOUNTANT"


def age_days(label):
    """LinkedIn relative date label ('5h', '2d', '1w', '1mo') to days. Unknown -> 999."""
    m = re.search(r'(\d+)\s*(mo|yr|y|w|d|h|m)\b', (label or "").strip(), re.I)
    if not m:
        return 999
    n, u = int(m.group(1)), m.group(2).lower()
    return {"h": 0, "m": 0, "d": n, "w": n * 7, "mo": n * 30, "y": n * 365, "yr": n * 365}[u]


# Repost hubs: people/pages whose headline is not a finance title but who post real UAE vacancies daily
# in a fixed template. See RESEARCH_LinkedIn_Post_Patterns_2026-12-02.md.
HUB_POSTERS = re.compile(
    r'(muhammad hassnain umar|tamer omar|merin mary joseph|mohammad bawadi|'
    r'uae careers|uae job hub|gcc finance insights|careers in dubai|arab1)',
    re.I
)


def is_relevant(p):
    """True if post is from a decision-maker/HR in the right domain."""
    headline = p.get("poster_headline", "")
    post_text = p.get("post_text", "")
    combined = headline + " " + post_text

    # must have hiring intent in post
    if not HIRING_KW.search(post_text):
        return False, "no hiring intent"

    # must mention a relevant role
    if not ROLE_KW.search(post_text):
        return False, "no role match"

    # accountant-only posts that are clerical / below the floor are skipped
    if not ROLE_FPA.search(post_text) and CLERICAL_RE.search(post_text) and not re.search(
            r'\b(senior accountant|management accountant|cost accountant|financial accountant|'
            r'general accountant|chief accountant|finance officer|accounts executive)\b', post_text, re.I):
        return False, "clerical accountant role"

    # too old
    if age_days(p.get("date_label", "")) > MAX_AGE_DAYS:
        return False, "post too old"

    # must be UAE context
    if not UAE_KW.search(combined):
        return False, "no UAE context"

    # Dubai only (Abu Dhabi allowed as low priority); posts located only in other emirates are skipped
    if not DUBAI_KW.search(post_text) and not ABU_DHABI_KW.search(post_text) and OTHER_EMIRATE_KW.search(post_text):
        return False, "outside Dubai (other emirate)"

    # poster must be manager+ or HR, or a known repost hub
    is_hub = bool(HUB_POSTERS.search(p.get("poster_name", "") + " " + headline))
    if not is_hub and not KEEP_SENIORITY.search(headline):
        return False, "poster not senior enough"

    # skip peers even if they slip through
    if not is_hub and PEER_FILTER.search(headline) and not KEEP_SENIORITY.search(headline):
        return False, "peer-level poster"

    return True, "ok"


def legit_score(p):
    """Simple quality signal: higher = more trustworthy post."""
    score = 0
    headline = p.get("poster_headline", "")
    post_text = p.get("post_text", "")
    emails = p.get("emails_in_post", [])

    # engagement signals
    if p.get("likes", 0) >= 10:
        score += 2
    elif p.get("likes", 0) >= 3:
        score += 1
    if p.get("comments", 0) >= 3:
        score += 1

    # corporate email (not gmail/yahoo)
    for e in emails:
        dom = e.split("@")[-1].lower()
        if not re.search(r'gmail|yahoo|hotmail|outlook\.com', dom):
            score += 2

    # known Dubai/UAE employers relevant to FP&A
    for firm in ["majid al futtaim", "emaar", "damac", "aldar", "adnoc", "enoc",
                 "emirates", "flydubai", "etihad", "du ", "etisalat", "e&",
                 "mashreq", "fab", "emirates nbd", "adcb", "hsbc", "standard chartered",
                 "kpmg", "deloitte", "pwc", "ey ", "ernst & young",
                 "al futtaim", "al tayer", "chalhoub", "azizi", "nakheel",
                 "dp world", "port", "dewa", "sewa", "expo", "vision 2030"]:
        if firm.lower() in headline.lower():
            score += 1
            break

    # post has meaningful length
    if len(post_text) > 200:
        score += 1

    # penalise: recruiter agency spam
    if re.search(r'apply now|click here|submit your application|our client', post_text, re.I):
        score -= 1

    return score


def action_type(p):
    """Classify what Ashnad should do."""
    emails = [e for e in p.get("emails_in_post", []) if not JUNK_EMAIL.search(e)]
    if emails:
        return "EMAIL", emails[0]
    if p.get("has_dm_cta"):
        return "DM", None
    return "CONNECT", None


def _company_from_headline(headline):
    h = headline
    if " at " in h:
        c = h.split(" at ")[-1]
    elif " | " in h:
        c = h.split(" | ")[-1]
    else:
        return ""
    c = re.split(r'[|•,]', c)[0]
    c = re.sub(r',?\s*(Dubai|Abu Dhabi|UAE|MENA|GCC|Sharjah)\s*$', '', c, flags=re.I)
    return c.strip()


def _first_name(name):
    name = re.sub(r'•.*', '', name)
    name = re.split(r',', name)[0]
    name = re.sub(r'\s*[-–]\s*(MBA|CFA|CMA|ACCA|CPA|CA|CIA|PhD|MSc|FCCA|ACA)\b.*', '', name, flags=re.I)
    parts = [p for p in name.split() if p and not re.match(
        r'^(dr|mr|ms|mrs|eng|ca|cpa|cfa|cma|acca|aca|fcca|mba|cia)\.?$', p, re.I)]
    return parts[0] if parts else name.split()[0] if name.split() else name


ROLE_HINT_RE = re.compile(
    r'(?:looking for|seeking|hiring|role of|position of|join as)\s+(?:a\s+|an\s+)?'
    r'((?:senior |lead |head of |junior |management |cost |general |financial |gl |)'
    r'(?:fp&a|financial analyst|finance analyst|financial planning|budgeting|management reporting|'
    r'commercial finance|cost analyst|budget analyst|accountant|finance officer|accounts executive)'
    r'[^\.,\n]{0,30})',
    re.I
)


def _role_hint(post_text):
    """Pull a short role phrase from the post for personalisation."""
    m = ROLE_HINT_RE.search(post_text)
    if m:
        hint = re.split(r'\s+(?:in|for|at|with|to|within|across|on|who|and|of|\||-)\b|\s+[|\-]\s', m.group(1))[0]
        return hint.strip().rstrip('.,') or None
    return None


def draft_dm(p, action):
    """Humanized drafts (see CLAUDE.md writing rules): no em dashes, no bullets, no sign-off boilerplate.
    Gets to the point in sentence one and closes with one direct question. Track-aware."""
    fn = _first_name(p.get("poster_name", "there"))
    comp = p.get("company") or _company_from_headline(p.get("poster_headline", ""))
    role_hint = p.get("role") or _role_hint(p.get("post_text", ""))
    act, email = action
    track = p.get("_track", "FP&A")
    acct = track == "ACCOUNTANT"

    ref = f"saw your post about the {role_hint} role" if role_hint else "saw your post on hiring"
    if comp:
        ref += f" at {comp}"

    # what he actually does today (all true per the master resume)
    if acct:
        doing = ("I run month end close and AP/AR across about 475 accounts at Promotech Advertising in Dubai, "
                 "and supported the annual IFRS audit")
        short_doing = "running month end close, AP/AR and audit support at Promotech"
    else:
        doing = ("I run month end close and management reporting for the CEO at Promotech Advertising in Dubai, "
                 "and moved the whole company from Tally to Odoo")
        short_doing = "running month end close and management reporting at Promotech"

    if act == "EMAIL":
        subject = f"CV for {role_hint}" if role_hint else "CV for the finance role"
        body = (
            f"Hi {fn},\n\n"
            f"{ref[0].upper() + ref[1:]} and wanted to send my CV across. "
            f"{doing}. Before that I was a Tax Analyst at EY in Bangalore. "
            f"My last day at Promotech is 30 Jan so I can join from early Feb. "
            f"Is the role still open?\n\n"
            f"Muhammed Ashnad\nmuhammedashnad@gmail.com"
        )
        return f"**Subject:** {subject}\n\n**Body:**\n{body}"

    elif act == "DM":
        msg = (
            f"Hi {fn}, {ref}. "
            f"I'm in Dubai {short_doing}, last day is 30 Jan. "
            f"Can I send my CV across?"
        )
        if len(msg) > 300:
            msg = msg[:297] + "..."
        return f"**LinkedIn DM:**\n> {msg}"

    else:  # CONNECT
        msg = (
            f"Hi {fn}, {ref}. "
            f"I'm in finance in Dubai and would like to be considered. Can I send my CV?"
        )
        if len(msg) > 200:
            msg = msg[:197] + "..."
        return f"**Connection note:**\n> {msg}"


if not os.path.exists(SRC):
    print(f"No posts file at {SRC}. Run LinkedIn posts harvest first.")
    exit(0)

# Load already-saved post URLs from HIRING_POSTS.md
_known_post_urls: set = set()
if os.path.exists(OUT):
    _hp_text = open(OUT, encoding="utf-8", errors="ignore").read()
    _known_post_urls = set(re.findall(r'https://www\.linkedin\.com/feed/update/[^\s)\]]+', _hp_text))
    _known_post_urls |= set(re.findall(r'\*\*Post:\*\*\s*(https://[^\s\n]+)', _hp_text))
    _known_post_urls |= set(re.findall(r'\*\*Post:\*\*\s*(li-post:[^\s\n]+)', _hp_text))
    print(f"Loaded {len(_known_post_urls)} existing post URLs from HIRING_POSTS.md")

raw = json.load(open(SRC))
print(f"Loaded {len(raw)} raw posts from JSON.")

kept = []
skipped_dups = 0
for p in raw:
    # dedup against already-saved posts
    post_url = p.get("post_url", "").split("?")[0].rstrip("/")
    if post_url and post_url in _known_post_urls:
        skipped_dups += 1
        continue

    ok, reason = is_relevant(p)
    if not ok:
        print(f"  skip ({reason}): {p.get('poster_name','?')} — {p.get('poster_headline','')[:50]}")
        continue
    score = legit_score(p)
    if score < -1:
        print(f"  spam ({score}): {p.get('poster_name','?')}")
        continue
    p["_score"] = score
    p["_track"] = post_track(p)
    p["_age"] = age_days(p.get("date_label", ""))
    p["_loc"] = 0 if DUBAI_KW.search(p.get("post_text", "")) else (2 if ABU_DHABI_KW.search(p.get("post_text", "")) else 1)
    p["_action"] = action_type(p)
    kept.append(p)

if skipped_dups:
    print(f"Skipped {skipped_dups} already-saved posts (dedup)")

# Sort: email actions first, then DM, then connect; within each Track A (FP&A) before Track B
# (accountant fallback), then freshest first, then score desc
ACTION_ORDER = {"EMAIL": 0, "DM": 1, "CONNECT": 2}
TRACK_ORDER = {"FP&A": 0, "BOTH": 0, "ACCOUNTANT": 1}
kept.sort(key=lambda p: (p["_loc"], ACTION_ORDER.get(p["_action"][0], 3), TRACK_ORDER.get(p["_track"], 1),
                         p["_age"], -p["_score"]))

print(f"Kept {len(kept)} relevant posts after filtering.")

# --- build section ---
section = [f"\n---\n\n## LinkedIn Hiring Posts, Batch {TODAY} ({len(kept)} posts)\n"]
section.append("**Sending is Ashnad's action.** Attach resume PDF to email outreach.\n")
section.append("Attach: FP&A / BOTH posts use `Muhammed_Ashnad_Resume.pdf` (master, repo root). "
               "ACCOUNTANT posts use `resumes/Muhammed_Ashnad_Accountant_Resume.pdf` (accountant-fallback master).\n")

by_action = {"EMAIL": [], "DM": [], "CONNECT": []}
for p in kept:
    by_action[p["_action"][0]].append(p)

action_labels = {
    "EMAIL":   "Email Outreach (highest priority)",
    "DM":      "LinkedIn DM (post says DM me)",
    "CONNECT": "Connection + Context (reference their post)",
}

for act_key in ["EMAIL", "DM", "CONNECT"]:
    grp = by_action[act_key]
    if not grp:
        continue
    section.append(f"\n### {action_labels[act_key]} ({len(grp)})\n")

    for i, p in enumerate(grp, 1):
        name = p.get("poster_name", "Unknown")
        headline = p.get("poster_headline", "")
        profile_url = p.get("poster_url", "")
        post_url = p.get("post_url", "")
        post_snippet = p.get("post_text", "")[:280].replace("\n", " ").strip()
        date_label = p.get("date_label", "")
        score = p["_score"]
        act_detail = p["_action"]
        emails_in_post = [e for e in p.get("emails_in_post", []) if not JUNK_EMAIL.search(e)]
        query = p.get("search_query", "")
        dm_draft = draft_dm(p, act_detail)

        section.append(f"#### {i}. {name}")
        section.append(f"- **Headline:** {headline}")
        if profile_url:
            section.append(f"- **Profile:** {profile_url}")
        if post_url:
            section.append(f"- **Post:** {post_url}")
        attach = ("resumes/Muhammed_Ashnad_Accountant_Resume.pdf" if p["_track"] == "ACCOUNTANT"
                  else "Muhammed_Ashnad_Resume.pdf")
        section.append(f"- **Track:** {p['_track']}  |  **Attach:** `{attach}`")
        section.append(f"- **Posted:** {date_label}  |  Legit score: {score}  |  Query: `{query}`")
        if emails_in_post:
            section.append(f"- **Email in post:** {', '.join(emails_in_post)}")
        section.append(f"- **Post preview:** _{post_snippet}..._")
        if p.get("note"):
            section.append(f"- **Note:** {p['note']}")
        section.append(f"- **Status:** PENDING")
        section.append(f"- **Draft:**\n")
        section.append(f"  {dm_draft.replace(chr(10), chr(10)+'  ')}\n")
        section.append(f"- **Ashnad's response:** —\n")

with open(OUT, "a", encoding="utf-8") as f:
    f.write("\n".join(section) + "\n")

print(f"\nAppended {len(kept)} hiring posts to HIRING_POSTS.md")
counts = {k: len(v) for k, v in by_action.items() if v}
for k, n in counts.items():
    print(f"  {action_labels[k]}: {n}")
