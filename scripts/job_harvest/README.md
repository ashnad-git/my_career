# Job Harvest Pipeline

Automated scrape → fit-filter → dedup → save-JD pipeline for the UAE finance-analyst job hunt.

## What it does
- Scrapes Indeed + LinkedIn (via `python-jobspy`) across UAE locations and ~32 finance keywords.
- Fit-filters EACH job on find: rejects wrong-domain / UAE-National-only / 6+ years-senior; keeps STRONG/GOOD/STRETCH.
- Dedups against every JD already in `jds/` (URL + normalised company|title signature).
- Saves each keeper as `jds/Company_Role_DATE.md` (verbatim JD + Portfolio Relevance) and is resumable via `state.json`.

## Sprint channels (from 2026-12-02, last working day 2027-01-30)
- **LinkedIn:** 80% hiring posts (`build_posts.py`, run first every session) / 20% LinkedIn job listings. The 80/20 applies only inside LinkedIn.
- **Naukrigulf + Indeed (+ GulfTalent, Bayt via Chrome):** own channel, maximum volume, `run_full.py` + browser sweeps.
- **Two tracks:** A = FP&A / Financial Analyst (primary). B = accountant fallback, saved as `🟣 FALLBACK` (Accountant, Senior/Management/Cost/GL/Financial/Reporting Accountant, Finance Officer, Accounts Executive). Junior/Assistant/AP-AR clerical roles are still rejected.
- **Dedup:** `jds/` + `state.json` + `APPLIED_ARCHIVE.md` (via `applied.py`). Applied roles are never re-saved or ranked.

## Run
```bash
python3 scripts/job_harvest/run_full.py indeed 70     # full Indeed sweep (3rd arg = hours_old; default 1200, use 72-240 for 'new only')
python3 scripts/job_harvest/run_full.py linkedin 40   # LinkedIn (rate-limited; small batches)
python3 scripts/job_harvest/dedup_today.py            # safe dedup of today's files vs archive
```

## Sources status (2026-08-28)
- Indeed: works. LinkedIn: works (rate-limits on large sweeps, run small).
- Bayt (403), Naukri API (recaptcha), Glassdoor (n/a UAE), Google (0) — blocked via jobspy.
- Naukrigulf / GulfTalent: use logged-in Chrome (browser automation) — slugs encode title/company/experience for cheap classify+dedup; fetch full JD with get_page_text.

## LinkedIn hiring posts
```bash
# After the Chrome harvest writes scratchpad/jobpipe/linkedin_posts.json:
python3 scripts/job_harvest/build_posts.py          # appends a dated batch to HIRING_POSTS.md
# Test on scratch files without touching the real log:
POSTS_SRC=/path/sample.json POSTS_OUT=/path/out.md python3 scripts/job_harvest/build_posts.py
```
`build_posts.py` keeps posts by decision-makers, owners, HR and recruiters (not peers), tags each `FP&A | ACCOUNTANT | BOTH`, drops posts older than 35 days and clerical accountant roles, sorts EMAIL > DM > CONNECT then Track A first then freshest, and writes humanized drafts (no em dashes).
