# LinkedIn Hiring Posts: Analysis of 23 Friend-Shared Links + Better Search Methods

**Date:** 2026-12-02 (+04)
**Input:** 23 links shared by a friend (1 LinkedIn job, 22 `lnkd.in/p/` posts, 1 duplicate). Ashnad had not opened or applied to any.
**Also used:** the first LinkedIn keyword harvest of the same day (8 queries, ~55 posts, 4 usable).
**Purpose:** (1) check each link, (2) learn where real UAE hiring posts come from, so the LinkedIn channel (80% of LinkedIn effort) finds more of them.

---

## 1. Verdict on every link

Track B = accountant fallback. Saved JDs are in `jds/` with the date 2026-12-02.

| # | Link | Role / company | Age | Verdict | Why |
|---|---|---|---|---|---|
| 1 | linkedin.com/jobs/view/4493618471 | Experienced Finance Executive, **BDO UAE**, Dubai | 1w | ❌ CLOSED | "No longer accepting applications". Best fit of the set (AP, journals, bank recs, audit prep, 2-4 yrs, professional services). JD saved |
| 2 | lnkd.in/p/dPdC6D4j | Accountant, **Dunes Specialized**, Sharjah | 3d | ❌ Likely closed | Deadline 30 Nov passed, "own visa" required, commenter says email bounces. JD saved |
| 3 | lnkd.in/p/dwcMbdZ7 | Accountant, **Azizi Developments** (email), Dubai | 1w | 🟣 Apply (stretch) | Wants manufacturing/industrial + inventory. Direct email to a named person. JD saved |
| 4 | lnkd.in/p/ddMxBxtq | Accountant, HVAC company, Sharjah, AED 6.5-7.5k | 1w | 🟣 Apply (stretch) | **Odoo ERP required**: strongest match seen. 5+ yrs UAE is the gap. JD saved |
| 5 | lnkd.in/p/d8rPf4hX | Senior Accountant, **Big Mart General Trading**, Ajman, AED 7.5-8.5k | 2w | 🟣 Apply (stretch) | Senior title, years not stated. JD saved |
| 6 | lnkd.in/p/eenf9fqw | Senior Accountant, Kinz Group (security services), Abu Dhabi | 2w | ❌ Skip | 5-8 yrs + large-workforce payroll/WPS specialist |
| 7 | lnkd.in/p/dMbGU6pe | Shipping Accountant, Hypersonic Shipping, Dubai, AED 4-5k | 3w | ❌ Skip | Below 5k floor; apply link is a Pakistani aggregator (irisfbr.pk) |
| 8 | lnkd.in/p/dudbRqnW | Accountant, **Al Hekmah Financial Bookkeeping & Taxation**, Dubai, AED 4.5-5.5k | 3w | 🟣 Apply | 2 yrs UAE fits. Zoho/QuickBooks gap. Salary at the floor. JD saved |
| 9 | lnkd.in/p/dsTbWUmW | Accountant, transportation company, UAE | 3w | 🟣 Apply | Duties match current role; CV by WhatsApp 0543007773; no salary. JD saved |
| 10 | lnkd.in/p/dCVrP4UQ | Chief Accountant, Ignite Search, Jebel Ali, up to AED 25k | 3w | ❌ Skip | Far too senior |
| 11 | lnkd.in/p/dRiSe6RJ | Accountant & Senior Accountant (Male), AL DIBEL, **Qatar** | 3w | ❌ Skip | Not UAE |
| 12 | lnkd.in/p/dc-bg-dq | Accountant, Transmission Line Electromechanical, Dubai, AED 6-7k | 3w | 🟣 Low | 3+ yrs in contracting required. JD saved |
| 13 | lnkd.in/p/dEBmXirK | Accountant, Mesaieed, **Qatar** | 3w | ❌ Skip | Not UAE |
| 14 | lnkd.in/p/dWGZ_mVz | "15 senior finance roles" list (GCC Finance Insights) | 3w | ❌ Skip roles | All CFO / Head / Manager level. **Useful as a source pattern** (see §3) |
| 15 | lnkd.in/p/dQvRgSRq | Accounts Receivable Officer, Elite Force, Dubai | 3w | ❌ Skip | AR-only clerical, 3 yrs AR |
| 16 | lnkd.in/p/dKDd9AhQ | Financial Accountant, listed tech co, **Doha** | 4w | ❌ Skip | Not UAE |
| 17 | lnkd.in/p/dyPXhMrF | Accountant, Chubby Cheeks Nursery, Dubai | 4w | ❌ Skip | Female only + education-sector experience mandatory |
| 18 | lnkd.in/p/dbBJm-tw | 2 hotel accountants, Dubai, AED 4,000 | 1mo | ❌ Skip | Sub-5k, manpower agency, "type YES" engagement bait |
| 19 | lnkd.in/p/dQWnz6f3 | GL Accountant, Abu Dhabi govt entity (Reach Group), AED 14-17k | 1mo | ❌ Skip | 5-8 yrs + qualified ACCA/CPA/CMA required |
| 20 | lnkd.in/p/dfyWPyc9 | General Accountant, **Muscat, Oman** | 4w | ❌ Skip | Not UAE |
| 21 | lnkd.in/p/d8JMJveb | Accountant, UAE, 2-5 yrs, gmail address | 4w | 🟠 Low trust | Generic gmail (ajobs.ae@gmail.com); a commenter says nobody replies |
| 22 | lnkd.in/p/dYNh-xi2 | "24 HR email contacts" (Emirates, Emaar, Al-Futtaim, Chalhoub...) | 4w | ℹ️ Reference | Not a job. General HR inboxes; poster says unverified |
| 23 | lnkd.in/p/dSdqgRzb (sent twice) | Accountant, Aspire, UAE, AED 3,500-4,000 | 4w | ❌ Skip | Below 5k floor |

**Summary:** 23 links → 0 Track A (FP&A/analyst) roles, 6 apply-able Track B roles (all stretch or low), 2 closed, 15 skip. Half the links were 3+ weeks old by the time they were checked.

---

## 2. What the posts have in common (patterns)

1. **Most come from a handful of "repost hubs", not employers.** 14 of 23 were posted by 5 people:
   - **Muhammad Hassnain Umar** (`/in/mhassnainumar`), 6 links. Template: `🚨 Hiring Alert! - <Role> | <City>, UAE / Salary: AED x to y / Apply Through: <link>`. Links go to **aehiring.com** or irisfbr.pk. His activity feed shows ~20 "Hiring Alert" posts per scroll, all domains mixed (accountant, nurse, sales, IT, KSA).
   - **Tamer Omar** (`/in/taomar`), 5 links. Reposts with direct employer emails; mixes UAE and Qatar.
   - **Merin Mary Joseph** (`/in/merinmjoseph`), 2 links. Same "Hiring Alert!" template.
   - **Mohammad Bawadi** (`/in/mohammad-bawadi-9925562b`), 2 links. Freelance recruiter; jobs + HR email lists.
   - Page-style hubs seen in the keyword harvest: **UAE CAREERS**, **UAE Job Hub**, **GCC Finance Insights**, Careers In Dubai, Arab1.ae.
2. **The real source is often a job site, not LinkedIn.** The "Hiring Alert" template links to **aehiring.com** (category pages, e.g. `aehiring.com/accountant-jobs/`, lists ~8 current UAE accountant jobs with employer names). That site can be checked directly like a job board.
3. **Salary is stated in most hub posts**, so the 5k AED floor can be applied before opening anything.
4. **Direct-from-hirer posts are rarer but better.** Kinz Group, Reach Group, Goodman Masson and BDO post their own roles with a corporate email. These have real accountability; gmail/WhatsApp-only posts are lower trust.
5. **Gating is common in accountant posts**: male/female only, nationality, "own visa", industry-mandatory (hotel, HVAC, contracting, education). Must be read before drafting outreach.
6. **Ashnad's visa note:** several posts ask for "own visa" or "visit visa, immediate". His visa is employer-sponsored and ends with Promotech; roles that sponsor are the realistic set.
7. **FP&A/analyst roles almost never appear in these hub feeds.** They show up from corporate TA people (Jumeirah, Al-Futtaim lists, Emirates Extrusion) or as LinkedIn Jobs. So for Track A, LinkedIn Jobs + company TA posts matter more than hubs.

---

## 3. Better ways to search LinkedIn (to put into the `posts` phase)

| Method | How | Why it is better |
|---|---|---|
| **A. Follow repost-hub activity feeds** | Open `linkedin.com/in/<hub>/recent-activity/all/` for each hub (list in §2), scroll, keep only finance/accounting UAE posts | One page = ~20 fresh posts, already in a fixed template (role, city, salary, link). Highest yield found so far |
| **B. Template queries** | Content search for the hub template: `"Hiring Alert" accountant Dubai`, `"Hiring Alert" financial analyst UAE`, `"Apply Through" accountant UAE`, `"Salary: AED" accountant Dubai` | Matches the format the hubs use, avoids job-seeker "open to work" noise |
| **C. Dubai-only queries** | Put "Dubai" in every query (Ashnad's rule 2026-12-02: Dubai only, Abu Dhabi last resort) | Removes Sharjah/Ajman/Qatar noise that made up a third of the friend's links |
| **D. Check the source site directly** | `aehiring.com/accountant-jobs/` (and the finance/analyst category if it exists) every 2-3 days | Same jobs as the hubs, earlier and with employer names. Treat as part of Channel 2 (boards) |
| **E. Corporate TA people for Track A** | Search posts by "Talent Acquisition" + company (Al-Futtaim, Majid Al Futtaim, Chalhoub, Al Tayer, Emaar, DP World) + "finance" | Where analyst roles actually appear (Jumeirah, Al-Futtaim, Emirates Extrusion examples) |
| **F. Past-24h daily** | `datePosted="past-24h"` once a day instead of past-week | Half of the friend's links were 3+ weeks old; early applicants get read |

**Do not rely on:** broad queries like "we are hiring finance analyst UAE" (returned global spam), OR-queries (LinkedIn ignores them and drifts), and engagement-bait posts ("type YES", "comment LINK", "follow our page to apply").

---

## 4. Changes made because of this
- `scripts/job_harvest/build_posts.py`: hub posters (above) are allowed even though their headlines are not finance titles.
- `.claude/commands/job-hunt.md` (`posts` phase): methods A to F added; aehiring.com added as a Channel 2 source.
- 8 JDs saved to `jds/`; apply-able ones added to `JOB_PIPELINE.md` Track B.

---

## 5. Second run, Dubai only (2026-12-02 evening): what actually worked

**Setup:** 12 Dubai content-search queries (past week, newest first) + 3 hub activity feeds = 128 posts collected, 58 passed the Dubai/finance/hiring filter, 17 read in full.

| Source | Posts read | Usable for Ashnad |
|---|---|---|
| Keyword content search (12 queries) | ~75 | 4 (MRBF Holding, Blanc Atelier, Nakshathra, Finance Executive DM) |
| Hub activity feeds (3 hubs) | ~55 | 0 new fits (mostly non-finance or Junior/sub-5k) |
| **LinkedIn Jobs listings (jobspy, Dubai, 2 weeks)** | see CHANGELOG | **Most Track A roles** (Mubadala Health, Al Tayer, ENGIE, MBRF, Baker Hughes, Yaumi, Al-Futtaim BP&A...) |

**Findings**
1. **Track A (FP&A/FA) roles come from LinkedIn Jobs, not posts.** Across both post runs only 2 FA posts were real and in reach (Emirates Extrusion, Al-Futtaim list). The listings sweep found dozens with full JDs. Recommendation: keep posts first for Track B and direct-contact roles, but run the listings sweep daily for Track A (it is automated and costs no browser time).
2. **Best posts are from company pages or in-house HR with a corporate email** (MRBF `hr@mrbf.com`, Blanc Atelier `careers@`, Nakshathra `hrgcc@`). Query that finds them: `"send your CV" accountant Dubai`, `"we are hiring" accountant Dubai`.
3. **Copy-paste template spam:** the same "Senior Accountant, Dubai, AED 8,000-10,000, share your CV with the recruiter" text was posted by 3+ unrelated people with no company and no email. Skip any post with no company and no contact route.
4. **Repost pages duplicate each other** (Hiring Now / Job Openings / HR Jobs posted the same Nakshathra ad). Dedup by body text, not poster.
5. **Hub feeds are low yield for finance in Dubai.** Keep them weekly, not daily.
6. **Gating is heavy in Dubai accountant posts:** Indian male only, hotel-industry mandatory, real-estate-developer mandatory, Russian-speaking, Emirati-only. About half the Dubai accountant posts fail on gating, not skills.
7. **Content search returns only ~5-9 posts per query** (no deep scroll). More distinct queries beat scrolling one query.

**Daily routine from now on**
1. Listings sweep (automated, Dubai, `hours_old=24`): `python3 -u -c "import sys;sys.path.insert(0,'scripts/job_harvest');from pipeline import run_batch,SEARCH_TERMS;run_batch(SEARCH_TERMS,['linkedin'],['Dubai'],results=40,hours=24)"`
2. Posts: the 12 Dubai queries with `past-24h`. Read only posts with a company name and a contact route.
3. Hub feeds: once a week.
