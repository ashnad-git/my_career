# Job Pipeline — Live Applications Tracker

**Purpose:** Every job Claude finds goes here. Ashnad applies. Status tracked every session.  
**Last Updated:** 2026-09-04  
**Rule:** Apply to every STRONG FIT and GOOD FIT job within 24 hours of it appearing here.

---

## HOW THIS WORKS

1. **Claude finds jobs** every session — searches LinkedIn, Indeed, Naukrigulf for current openings
2. **Jobs added here** with direct URL, fit assessment, key requirements, and tailoring note
3. **Ashnad applies** within 24 hours of each job being added (or flags if genuinely not suitable)
4. **Status updated** at start of next session — what was applied to, any responses

---

## FIT RATING SYSTEM

| Rating | Meaning | Action |
|---|---|---|
| ✅ STRONG FIT | Experience + education matches well, apply today | Apply immediately, write cover letter |
| 🟡 GOOD FIT | Some gap but worth applying — EY brand + M.Sc. covers it | Apply with tailored cover letter |
| 🟠 STRETCH | Significant experience gap — low conversion but worth volume | Easy Apply only, no cover letter |
| ❌ NOT SUITABLE | UAE National only / 5+ yrs FP&A / wrong domain | Skip |

---

## ❌ RECLASSIFIED NOT SUITABLE — 2026-09-04 (title auto-tags corrected after reading full JDs)

The harvest pipeline auto-tags "STRONG FIT" from the job **title**, not the JD text. On reading the full JDs, the roles below are hard-gated or mismatched. They have been flipped to ❌ NOT SUITABLE in the batch tables and removed from the apply queue. **Their JDs stay in `jds/` for skill-frequency / portfolio reference only — do not apply.**

| Job | Reason not applicable |
|---|---|
| Rakbank — Financial Analyst | UAE National only |
| Rakbank — Financial Analyst (FP&A) | UAE National only |
| Al Tayer — Finance Analyst, Retail Finance | CA qualified + 4–5 yrs post-qualification |
| Bukhatir — FP&A Analyst | CFA Level 1 mandatory |
| Shamal Holding / Shamal LLC (same JD) | CA/ACCA/CPA + min 5 yrs (duplicate) |
| PFC Group — Finance Associate | 5 yrs UAE construction/contracting |
| Gulftainer — Financial Planning Analyst | 5+ yrs FP&A + CA/CFA/MBA (senior) |
| Elliott Company — Financial Analyst | professional accounting qualification + 4–6 yrs |
| PCS Gulf — Project Financial Analyst | CS/IS/Engineering degree; IT project-admin role |
| Vrtual CFO — Finance Associate | CA Final / CA inter required |
| Greenbull — Junior Financial Analyst | French fluency required |
| 3C Metal — Junior Financial Controller (VIE) | French VIE graduate programme |
| Hire Rightt — Financial Analyst, Emarati Talent | Nationality-gated |
| MTL Human Resources — Junior Finance Associate | 30-working-day temp gig |

**Inflated STRONG → corrected to GOOD (still applicable, kept in pipeline):** Aspen Pharma/Holdings Commercial Finance Analyst (4–5 yrs pharma preferred), STAR Services Budget Analyst + Sr Financial Analyst (Abu Dhabi agency), Fruitful Day Cost Controller (cost, not FP&A), WhiteCrow Infrastructure Finance Analyst (graduate-only 0–2 yrs). Huda Beauty (5–10 yrs) and Client of Michael Page FP&A (4–9 yrs) already sit as STRETCH/GOOD.

**Tailored resumes built 2026-09-04 (hr-audit before → after):** Eaton FP&A Analyst (54 → ~72, stretch), MENA Careers Financial Analyst (48 → ~65, stretch), MishiPay Finance Associate (65 → ~82, strong — full JD fetched). MENA + MishiPay + Eaton PDFs in `resumes/`.

---

## ACTIVE PIPELINE — TO APPLY

*(Jobs found, not yet applied — apply within 24 hours of appearing here)*

**APPLY THIS SESSION — NAFFCO ✅ DONE**

| # | Company | Role | Fit | Found | Deadline | URL | JD Saved |
|---|---|---|---|---|---|---|---|
| 7 | TotalEnergies | FP&A and Economist | 🟠 STRETCH | 2026-08-20 | Aug 25 | https://www.linkedin.com/jobs/view/4440531428 | ✅ jds/ |
| 8 | Huda Beauty | Finance Analyst – MEAI (Fixed Term) | 🟠 STRETCH | 2026-08-20 | Aug 25 | https://www.linkedin.com/jobs/view/4448961337 | ✅ jds/ |
| 10 | Sundus | Budget Analyst (Abu Dhabi) | 🟠 STRETCH | 2026-08-20 | Aug 26 | https://www.linkedin.com/jobs/view/4441466287 | ✅ jds/ |
| 11 | Mohamed Hilal Group | Financial Analyst (Sharjah) | 🟠 STRETCH | 2026-08-20 | Aug 26 | https://www.linkedin.com/jobs/view/4454495190 | ✅ jds/ |
| 12 | ENGIE Middle East | Financial Analyst AMEA (Dubai) | ❌ NOT SUITABLE | 2026-08-20 | — | https://www.linkedin.com/jobs/view/4453086996 | ✅ jds/ |
| 13 | Khazna Data Centers | Financial Modeller (Dubai) | 🟠 STRETCH | 2026-08-20 | Aug 28 | https://www.linkedin.com/jobs/view/4445665949 | ✅ jds/ |
| 15 | AD Ports Group | Analyst — Treasury (Abu Dhabi) | 🟠 STRETCH | 2026-08-20 | Aug 28 | https://www.linkedin.com/jobs/view/4444301466 | ✅ jds/ |
| 16 | Mega Health Insurance Brokers | Financial Analyst (Dubai) | 🟡 GOOD FIT | 2026-08-21 | — | https://www.linkedin.com/jobs/view/4457300095 | ✅ jds/ | CLOSED — no longer accepting |
| 17 | Al Tayer Group | Business Support Analyst – Beauty Distribution (Dubai) | 🟡 GOOD FIT | 2026-08-21 | — | https://ae.indeed.com/jobs?q=Business+Support+Analyst+Beauty+Al+Tayer&l=Dubai | ✅ jds/ | ✅ APPLIED 2026-08-23 |
| 18 | ABDULLA ALARIF HOLDING | Strategy Analyst (Dubai) | 🟠 STRETCH | 2026-08-21 | — | https://ae.indeed.com/viewjob?jk=2d7e2a232b5b4d05 | ✅ jds/ | ✅ APPLIED 2026-08-25 |

**⏳ PENDING — JD not fully fetched yet (retry next session):**
- Confidential Company (Naukrigulf) — Financial Analyst Junior (2–3 yrs, Dubai) — https://www.naukrigulf.com/financial-analyst-junior-jobs-in-dubai-uae-in-confidential-2-to-3-years-n-jid-030726000985

**❌ RULED OUT today:**
- Siemens Energy — Project Controller — "extensive experience" required → NOT SUITABLE

**NOT SUITABLE — archived this session (full JDs read):**
- ENGIE Middle East (4453086996) → ❌ 6-8yr + AIFA project finance specialist
- IN2 Junior Pricing Analyst (4453867556) → ❌ bid/proposal pricing for NGO sector
- Checkout.com Senior Analyst Payments (4432358665) → ❌ treasury/payments ops, 1,689 applicants
- edari FP&A Specialist EPBCS/Hyperion (4452423103) → ❌ 5yr + Oracle EPBCS mandatory + Abu Dhabi
- Socium Financial Planning Specialist (4451683586) → ❌ 5-week contract, conflicts with employment
- Property Finder Associate Commercial Analytics (4444436089) → ❌ 4-7yr, IIT/IIM education targeted
- Mohamed Hilal Group (4454495190) → 🟠 STRETCH re-rated (retail exp strongly preferred, gap)
- AD Ports Treasury (4444301466) → 🟠 STRETCH (treasury ≠ FP&A; Abu Dhabi)
- Bukhatir BEAM FP&A Analyst (4456090385) → ❌ CFA Level 1 mandatory + Sharjah (2026-08-21)
- 21 other LinkedIn IDs seen 2026-08-21 → ❌ All NOT SUITABLE (AML/KYC, national-only, senior-level, hospitality, remote): 4454142889, 4454103324, 4456486824, 4455483391, 4457075181, 4455421521, 4455405127, 4453413477, 4453425490, 4456171296, 4436089110, 4455579934, 4454476637, 4457071117, 4437002976, 4455149366, 4441593711, 4451718020, 4451260020, 4451239023, 4457062657

**Removed from Active — re-rated after reading full JDs:**
- WSP Middle East (4406461268) → ❌ NOT SUITABLE (CFA/CPA/CA required, Oracle/Hyperion required) → jds/ saved
- Ounass Financial Analyst (4448560274) → ❌ NOT SUITABLE (CA mandatory, SAP required) → jds/ saved

---

## BATCH 1 — 2026-08-20 (Live Search Results — Detailed)

### 🔴 APPLY TODAY — Chalhoub Group FP&A Associate I (Zimmermann)
- **URL:** https://www.linkedin.com/jobs/view/4452830346
- **Posted:** 1 day ago — FRESH. Actively reviewing applicants.
- **Location:** Dubai, UAE — Hybrid
- **Apply via:** LinkedIn Easy Apply
- **Why STRONG FIT:** This is the role we analysed in full in Phase 1C. Chalhoub Group is the luxury distributor for Zimmermann, Louis Vuitton, Cartier, Dior in the Middle East. Full JD confirms: Advanced Excel required, SAP preferred (not required), P&L variance commentary, budgeting, board presentation support. ACCA not required. M.Sc. + 3 yrs finance experience = qualified.
- **Tailoring note:** Lead with luxury retail context ("drawn to FP&A in a multi-brand retail environment"), ERP migration (Odoo = operational finance experience), M.Sc. Financial Economics. Use the cover letter formula below.

**Cover letter (copy-paste, personalise the bracketed parts):**
> "Chalhoub Group's position as the Gulf's leading luxury goods distributor — with 14+ global brands including Zimmermann — makes this FP&A Associate I role a compelling next step. My background includes 3+ years of finance and accounting experience (EY + Promotech), an M.Sc. in Financial Economics, and hands-on ERP implementation experience that maps directly to the operational finance requirements of this role. I am actively building FP&A competencies through independent portfolio projects (budgeting models, variance analysis, Power BI dashboards) and am eager to contribute to Chalhoub's FP&A function from day one."

---

### NAFFCO — FP&A Analyst
- **URL:** https://www.linkedin.com/jobs/view/4450359617
- **Posted:** 1 week ago · 100+ applicants
- **Location:** Dubai, On-site
- **Salary (Indeed):** AED 8,000–12,000/month (confirmed)
- **Apply via:** LinkedIn (Responses managed off LinkedIn)
- **Requirements:** 2–4 yrs FP&A/financial analysis, Advanced Excel, ERP (Oracle/Dynamics/Power BI). ACCA/CIMA/CFA advantage.
- **Ashnad fit:** Gap is FP&A title, but 3+ yrs total finance, ERP migration story, M.Sc. worth applying.
- **Tailoring:** Industrial/manufacturing FP&A → mention Odoo ERP migration + systems background. "2-4 yrs FP&A preferred" → frame EY + Promotech as finance foundation, not just accounting.

---

### Eaton — FP&A Analyst (Manufacturing Finance)
- **URL:** https://www.linkedin.com/jobs/view/4438724370
- **Posted:** 1 week ago (reposted) · 100+ applicants
- **Location:** Dubai, On-site
- **Company:** Global power management MNC — structured FP&A team
- **Tailoring:** Manufacturing/industrial finance → ERP migration is directly relevant. Eaton is process-driven → highlight systematic approach. MNC → EY brand helps.

---

### GBM — Financial Analyst
- **Posted:** 1 day ago · Easy Apply
- **Location:** Dubai, On-site
- **Company:** GBM (Gulf Business Machines) — technology company, from Phase 1C research
- **Find URL:** Search LinkedIn: "GBM Financial Analyst Dubai" → it appeared in today's search as 1 day old
- **Tailoring:** Tech company → Python/automation background differentiates. Tech FP&A often involves SaaS/subscription revenue modelling.

---

### Al Khayyat Investments (AKI) — Finance Analyst FP&A Central Finance
- **Posted:** 1 week ago · Easy Apply
- **Location:** Dubai, On-site
- **Company:** AKI — diversified conglomerate (FMCG, retail, foodservice). UAE family business. Good entry point.
- **Find URL:** Search LinkedIn: "Al Khayyat Investments Finance Analyst FP&A"
- **Tailoring:** Conglomerate multi-entity FP&A → consolidation, MIS packs. ERP migration background resonates.

---

### WSP in the Middle East — Financial Analyst
- **Posted:** 3 days ago
- **Location:** Dubai, Hybrid
- **Company:** WSP — global engineering/consultancy firm, structured finance team
- **Tailoring:** Consultancy finance → project-based P&L, cost recovery. EY background (professional services) resonates.

---

### TotalEnergies — FP&A and Economist
- **Posted:** 2 weeks ago
- **Location:** Dubai
- **From Phase 1:** Confirmed in Phase 1C — French MNC, structured FP&A, energy sector
- **Tailoring:** Energy/industrial → Odoo ERP + M.Sc. Financial Economics (economics angle plays well here). "Economist" in title = macro awareness valued.

---

### Huda Beauty — Finance Analyst MEAI (Fixed Term)
- **URL:** https://www.linkedin.com/jobs/view/4448961337
- **Posted:** 2 weeks ago
- **Location:** Dubai
- **Note:** Fixed term contract — valid entry point. Beauty/FMCG FP&A. Regional (MEAI) scope.
- **Tailoring:** Consumer brand FP&A → Promotech retail background is adjacent. Contract = lower competition than perm roles.

---

### Ounass — Financial Analyst (Temp)
- **URL:** https://www.linkedin.com/jobs/view/4448560274
- **Posted:** 2 weeks ago
- **Location:** Dubai
- **Company:** Ounass — luxury e-commerce (Al Tayer Group subsidiary)
- **Note:** Temp role — excellent entry point. Luxury e-commerce FP&A. Al Tayer Group is a top employer.
- **Tailoring:** E-commerce FP&A → revenue mix (online vs. offline), digital channel analytics. Python/data background differentiates.

---

### Sundus — Budget Analyst
- **Posted:** 1 week ago · Easy Apply
- **Location:** Abu Dhabi (not Dubai — commute consideration or relocation)
- **Company:** Sundus — UAE staffing/outsourcing firm placing analysts. Likely client placement.
- **Tailoring:** Budget Analyst = pure budgeting focus → Project 1 (FP&A model) directly demonstrates this. Easy Apply = fast.

---

## INDEED UAE — Confirmed Live (2026-08-20)

| Company | Role | Salary | Location | Notes |
|---|---|---|---|---|
| NAFFCO | FP&A Analyst | AED 8,000–12,000/month | Dubai | Same as LinkedIn listing — confirmed salary |
| SS Perfume Global | Senior Manager Finance | AED 21,000–26,000/month | Dubai | Too senior |
| IFS | Senior FP&A Manager (Global ARR) | — | Dubai | Too senior |
| Al-Futtaim | Head of FP&A | — | Dubai | Too senior |
| Al-Futtaim | UAE National Asst Manager Finance Control | — | Dubai | UAE National only |
| Emirates Group | Finance Data Analytics Manager | — | Dubai | Too senior / different focus |

*Indeed UAE today is showing mostly senior roles. LinkedIn is the better source for analyst-level roles right now.*

---

## APPLIED — AWAITING RESPONSE

| # | Company | Role | Date Applied | Method | Follow-up Date | Status |
|---|---|---|---|---|---|---|
| 1 | Chalhoub Group | FP&A Associate I (Zimmermann) | 2026-08-20 | LinkedIn Easy Apply | 2026-08-27 | Applied |
| 2 | GBM | Financial Analyst | 2026-08-20 | LinkedIn Easy Apply | 2026-08-27 | Applied — STRETCH (re-rated from STRONG; 5yr req, 200+ applicants) |
| 3 | NAFFCO | FP&A Analyst | 2026-08-20 | NAFFCO TeamTailor portal | 2026-08-27 | Applied — tailored PDF (audit-fixed) |
| 4 | Al Khayyat Investments (AKI) | Finance Analyst FP&A – Central Finance | 2026-08-20 | LinkedIn Easy Apply | 2026-08-27 | Applied — master PDF, STRETCH |
| 5 | Eaton | FP&A Analyst (Manufacturing Finance) | 2026-08-20 | Eaton Eightfold portal | 2026-08-27 | Applied — master PDF, STRETCH (SAP must-have gap noted) |
| 6 | dubizzle (Bayut) | Associate Commercial Analyst | 2026-08-20 | Workable portal | 2026-08-27 | Applied — tailored PDF (audit-fixed, 68→72/100) GOOD FIT |
| 7 | TotalEnergies | FP&A and Economist | 2026-08-23 | TotalEnergies careers portal | 2026-08-30 | Applied — master PDF, STRETCH. Skills: Financial Statement Analysis, International Accounting Standards, Financial Modeling, Budget Analysis, Microsoft Excel |
| 8 | Huda Beauty | Finance Analyst – MEAI (Fixed Term) | 2026-08-23 | LinkedIn Easy Apply | 2026-08-30 | Applied — master PDF, STRETCH. Cover letter written. |
| 9 | Mohamed Hilal Group | Financial Analyst (Sharjah) | 2026-08-23 | LinkedIn Easy Apply | 2026-08-30 | Applied — master PDF, STRETCH. |
| 10 | Sundus | Budget Analyst (Abu Dhabi) | 2026-08-23 | — | — | CLOSED — no longer accepting applications. |
| 11 | Khazna Data Centers | Financial Modeller (Dubai) | 2026-08-23 | LinkedIn Easy Apply | 2026-08-30 | Applied — master PDF, STRETCH. |
| 12 | AD Ports Group | Analyst — Treasury (Abu Dhabi) | 2026-08-23 | Oracle HCM portal | 2026-08-30 | Applied — master PDF, STRETCH. Ashnad completed form. |
| 13 | Al Tayer Group | Business Support Analyst – Beauty Distribution (Dubai) | 2026-08-23 | Oracle HCM portal | 2026-08-30 | Applied — tailored PDF + cover letter. GOOD FIT. |
| 14 | ABDULLA ALARIF HOLDING | Strategy Analyst (Dubai) | 2026-08-25 | Indeed Easy Apply | 2026-09-01 | Applied — master PDF. STRETCH. |
| 15 | ITP Media Group | Assistant Management Accountant (Dubai) | 2026-08-25 | Indeed Easy Apply | 2026-09-01 | Applied — tailored PDF. STRONG FIT. |
| 16 | NEP Singapore, India & MENA | Commercial Finance Analyst (Dubai) | 2026-08-25 | Indeed portal | 2026-09-01 | Applied — tailored PDF. STRONG FIT. Audit score 66/100 (structural gap: 3-5yr required). |

---

## RESPONSES RECEIVED

| Company | Role | Date Applied | Response Date | Response Type | Next Step |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

---

## REJECTED / CLOSED

| Company | Role | Date Applied | Outcome | Reason (if known) |
|---|---|---|---|---|
| — | — | — | — | — |

---

## COVER LETTER FORMULA
*(Use for every STRONG FIT and GOOD FIT application — 3 sentences max)*

**Sentence 1:** Why this company specifically (mention something real about them — sector, brand, size)  
**Sentence 2:** What you bring that matches their JD (use their exact words where possible)  
**Sentence 3:** What you'll do for them in the role (forward-looking, analytical framing)

**Example (Chalhoub Group):**
> "Chalhoub Group's position as the leading luxury goods distributor in the Middle East makes this FP&A Associate I role particularly compelling — the scale of financial planning across 14+ brands is exactly the environment I want to develop in. My background in ERP migration at Promotech, combined with my M.Sc. in Financial Economics and ongoing CMA pursuit, directly maps to the technical and analytical requirements of this role. I am building an FP&A portfolio (budgeting models, variance analysis, Power BI dashboards) and am keen to apply that analytical capability within Chalhoub's FP&A function from day one."

---

## ROLE TITLE VARIANTS TO SEARCH
*(Use all of these — same job, different titles)*

- FP&A Associate / FP&A Analyst / FP&A Executive
- Financial Analyst / Finance Analyst / Financial Planning Analyst
- Management Reporting Analyst / MIS Analyst / Reporting Analyst
- Business Analyst (Finance) / Commercial Analyst
- Planning Analyst / Budget Analyst / Finance Executive
- Finance Business Partner (junior) / Finance Controller (junior)

---

## JOB BOARD URLS TO CHECK WEEKLY

| Platform | Search URL | Frequency |
|---|---|---|
| LinkedIn | linkedin.com/jobs → "FP&A analyst Dubai" + "Financial Analyst Dubai" | Every session |
| Indeed UAE | indeed.com/jobs?q=FP%26A+analyst&l=Dubai%2C+UAE | Every session |
| Naukrigulf | naukrigulf.com/fp-a-analyst-jobs-in-uae | 2x/week |
| Bayt | bayt.com/en/jobs/financial-analyst-jobs-in-dubai | 2x/week |
| GulfTalent | gulftalent.com/jobs/financial-analyst-jobs | Weekly |
| LinkedIn (people posts) | Search: "hiring financial analyst Dubai" (past week, posts) | Weekly |

---

## RECRUITER CONTACTS (from Phase 1 research)

| Recruiter | Company | Email | Notes |
|---|---|---|---|
| Talha Sajjad | Synthify HR Solutions | talha.sajjad@synthify.ae | Financial Analyst at CFD/Forex — values trading background |
| Hensa Bhatia | Fin-Storm | careers@fin-storm.com | Investment Analyst, DIFC, DCF/valuation focus |
| Nupur | Future Tense HR | nupur@futuretensehr.com | General finance recruiter |
| Maleek | Talent Source Consults | maleek@talentsourceconsults.com | Finance placements |

---

---

## SESSION 2026-08-25 — BULK SEARCH (82 new JDs)

**Method:** JobSpy (Indeed, 20+ keyword searches) + crawl4ai (Bayt, GulfTalent, Naukrigulf) + browser extraction  
**Tool answered:** JobSpy (`python-jobspy`) is now the primary Indeed scraper — free, no auth needed, full JD returned  
**Total JD files in jds/:** 110 (28 pre-existing + 82 new today)

### ✅ STRONG FIT — Apply immediately

| # | Company | Role | Source | URL / Job ID | JD Saved |
|---|---|---|---|---|---|
| 19 | ITP Media Group | Assistant Management Accountant | Indeed | https://ae.indeed.com/viewjob?jk=76bec186c0f27329 | ✅ |
| 20 | Greenbull Dubai | Junior Financial Analyst (AED 15–18k/month) | Indeed | https://ae.indeed.com/viewjob?jk=5470dd9ed1387d64 | ❌ NOT SUITABLE — French fluency required (hidden in Indeed preview) |
| 21 | zcreatix | Junior Finance Analyst | Indeed (JobSpy) | https://ae.indeed.com/viewjob | ✅ |
| 22 | Confidential | Junior Process Performance Analyst | Naukrigulf | jid-130826000672 | ✅ |
| 23 | Property Finder / Bayt | Associate Commercial Analyst | Bayt | BT-74868496 / BT-74866070 | ✅ |
| 24 | NEP Singapore | Commercial Finance Analyst | Indeed | https://ae.indeed.com/viewjob?jk=4c8377bbab0ef6c5 | ✅ |

### 🟡 GOOD FIT — Apply this week

| # | Company | Role | Source | Job ID | JD Saved |
|---|---|---|---|---|---|
| 25 | Black Pearl | Financial Analyst FP&A | Bayt | BT-5472291 | ✅ |
| 26 | Michael Page | FP&A Analyst | Bayt | BT-5478477 | ✅ |
| 27 | Fresha | Finance Analyst | Bayt | BT-74569901 | ✅ |
| 28 | Rapyd | Financial Operations Analyst | GulfTalent | GT-617022 | ✅ |
| 29 | Taptap Send | Finance Reconciliation Analyst | GulfTalent | GT-608935 | ✅ |
| 30 | Abbott | Finance Analyst | GulfTalent | GT-601337 | ✅ |
| 31 | Leading Investment Company | BI & Digital Transformation Analyst | GulfTalent | GT-612094 | ✅ |
| 32 | Talent Bridge HR | Financial Analyst | GulfTalent | GT-617711 | ✅ |
| 33 | Delphi Star Training Center | Financial Analyst | GulfTalent | GT-620471 | ✅ |
| 34 | Halian | Finance Data Analytics & Automation Consultant | Bayt | BT-74838895 | ✅ |
| 35 | Confidential | Strategic Business Analyst (2–5yr) | Naukrigulf | jid-120826001180 | ✅ |
| 36 | Ladwig Consulting Client | Financial Analyst (2–7yr) | Naukrigulf | jid-130826500252 | ✅ |
| 37 | Bahmani Manufacturing | Financial Analyst FP&R (3–8yr, Big 4) | Naukrigulf | jid-250826000673 | ✅ |
| 38 | AEJEA-POML Corporate | MCV Finance Business Partner (maritime) | Indeed | jk-0409304582cb919a | ✅ |
| 39 | Milele | Finance Executive (AP/ops/month-end) | Indeed | jk-e447160cbfebe473 | ✅ |
| 40 | Huda Beauty | Finance Analyst – MEAI Fixed Term | Indeed | jk-31bde5c27f0621e1 | ✅ |
| 41 | Atlantis The Palm | Revenue Analyst – Rooms | Indeed (JobSpy) | — | ✅ |
| 42 | IHG Hotels & Resorts | Cluster Revenue Analyst – DFC | Indeed (JobSpy) | — | ✅ |
| 43 | Danube Group | Merchandise Analyst | Indeed (JobSpy) | — | ✅ |
| 44 | Delivery Hero (InstaShop) | Business Analyst | Indeed (JobSpy) | — | ✅ |
| 45 | Johnson Controls | iScala Functional Analyst (ERP finance) | Indeed (JobSpy) | — | ✅ |
| 46 | Al Tayer Group | Finance Analyst – Retail Finance | Bayt / Indeed | BT-75060496 / jk-18a689b7a1730655 | ❌ NOT SUITABLE |
| 47 | Finclutech FZO | Technical Business Analyst | Indeed (JobSpy) | — | ✅ |
| 48 | Keolis | Performance Analyst | Indeed (JobSpy) | — | ✅ |
| 49 | Ocean Rubber Factory | Business Analyst (Sharjah) | Naukrigulf | jid-030826001102 | ✅ |
| 50 | Sundus Consultancy | Budget Analyst (Abu Dhabi) | Naukrigulf | jid-200726000797 | ✅ |
| 51 | Confidential | Financial Planning & Reporting Analyst | Naukrigulf | jid-160726001022 | ✅ |
| 52 | EDI Staffbuilders | Treasury Analyst | Naukrigulf | jid-010726500973 | ✅ |
| 53 | Confidential | Financial Analyst (5–6yr, Dubai) | Naukrigulf | jid-140726001142 | ✅ |

### 🟠 STRETCH — Easy Apply only (volume play)

| # | Company | Role | Source | Notes |
|---|---|---|---|---|
| 54 | Al Futtaim | Senior Financial Analyst (4–6yr) | Naukrigulf/Bayt | jid-130826000525 + BT-5476792 |
| 55 | Talent21 | Senior Business Analyst – Oracle ERP Fusion | Naukrigulf | jid-170826501085 |
| 56 | Bahmani Group | Financial Analyst FP&R (CA/ACCA mandatory) | Indeed | jk-c85125ce4adf4ab7 |
| 57 | Dicetek LLC | Finance & Projects Data Analyst (Oracle Fusion) | Indeed | jk-4115e4ea1fef62d1 |
| 58 | Sephora | FP&A Lead | Indeed (JobSpy) | "Lead" = senior but company is strong |
| 59 | WSP Middle East | Financial Analyst (3–5yr) | Naukrigulf | jid-160626501438 |
| 60 | Sr. Financial Analyst | Various (Bayt) | Bayt | BT-74809067, BT-75026525 |
| 61 | TECHORBIT TRADING | Senior Analyst Finance Strategy | Indeed (JobSpy) | CMA required |
| 62 | XAD Technologies | Senior Business Analyst | Indeed (JobSpy) | IT-focused |
| 63 | UNISON Group | Lead Business Analyst – Lending Products | Naukrigulf | jid-230426500569 |

### ❌ NOT SUITABLE — Documented, do not apply

| Company | Role | Reason |
|---|---|---|
| Greenbull Dubai | Junior Financial Analyst | French fluency required — not visible in Indeed preview, found on full application page. Resume built but do not apply. |
| Binance | Business Analyst | Mandarin/Chinese language required (bilingual JD) |
| Imdaad LLC | Financial Analyst | UAE National only |
| TG Holding | Settlement & Data Analyst | Chinese speaker required |
| DICETEK LLC | Business Analyst Arabic Speakers | Arabic mandatory |
| Various | Senior Accountants, Cost Engineers, QS | Wrong field — accounting/construction |

---

**Last job search run:** 2026-08-25  
**Next scheduled search:** Next session  
**Search terms used 2026-08-25:** JobSpy (20 Indeed queries), Bayt (7 search pages), Naukrigulf (10 search pages), GulfTalent (4 search pages)

## NEW BATCH — 2026-08-28 (automated multi-source harvest: Indeed + LinkedIn)

**91 net-new apply-ready JDs saved to jds/ this session — all deduped vs the 117-file archive and fit-audited.**

| # | Fit | Company | Role | Location | Source | URL |
|---|---|---|---|---|---|---|
| 1 | ❌ NOT SUITABLE | 3C METAL | (VIE - Volontariat International en Entreprise) - Junior Financial Controller F/M | Dubai, DU, AE | indeed | https://ae.indeed.com/viewjob?jk=b9bbdbfc483dd8b7 |
| 2 | 🟡 GOOD FIT | Aspen Pharma Group | Commercial Finance Analyst - Europe & Middle East | Dubai, Dubai, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4459003771 |
| 3 | 🟡 GOOD FIT | Fruitful Day | Cost Controller / Junior Accountant | Dubai, DU, AE | indeed | https://ae.indeed.com/viewjob?jk=599915fcb0675c5c |
| 4 | ❌ NOT SUITABLE | Gulftainer | Financial Planning Analyst | Sharjah Emirate, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4443699157 |
| 5 | ❌ NOT SUITABLE | Hire Rightt - Executive Search & HR Advisory | Financial Analyst - Emarati Talent. | Dubai, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4457699840 |
| 6 | ✅ STRONG FIT | MENA Careers | Financial Analyst | Dubai, Dubai, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4457736787 |
| 7 | ❌ NOT SUITABLE | MTL HUMAN RESOURCES CONSULTANCIES | Junior Finance Associate | Abu Dhabi, AZ, AE | indeed | https://ae.indeed.com/viewjob?jk=ad99d7295164afdb |
| 8 | ❌ NOT SUITABLE | PCS Gulf | Project Financial Analyst | Dubai, Dubai, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4444746574 |
| 9 | ❌ NOT SUITABLE | PFC Group | Finance Associate | Dubai, DU, AE | indeed | https://ae.indeed.com/viewjob?jk=0cb464872cb56955 |
| 10 | ❌ NOT SUITABLE | Rakbank | Financial Analyst | Salary: Not specified | linkedin | https://www.linkedin.com/jobs/view/4436751960 |
| 11 | ❌ NOT SUITABLE | Rakbank | Financial Analyst - Financial Planning & Analysis | Salary: Not specified | linkedin | https://www.linkedin.com/jobs/view/4441452471 |
| 12 | 🟡 GOOD FIT | STAR Services | Budget Analyst | Abu Dhabi, AZ, AE | indeed | https://ae.indeed.com/viewjob?jk=af3a7f589feea211 |
| 13 | 🟡 GOOD FIT | STAR Services | Sr.Financial Analyst | Abu Dhabi, AZ, AE | indeed | https://ae.indeed.com/viewjob?jk=9b546f3b34840122 |
| 14 | ❌ NOT SUITABLE | Shamal Holding | Associate - Financial Reporting | Dubai, Dubai, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4456242086 |
| 15 | ❌ NOT SUITABLE | Shamal LLC | Associate - Financial Reporting | Dubai, DU, AE | indeed | https://ae.indeed.com/viewjob?jk=97867accd5b10614 |
| 16 | ❌ NOT SUITABLE | VRTUAL CFO FINANCIAL CONSULTANTS | Finance Associate – CA Final / CA inter with experience | Mussafah, AZ, AE | indeed | https://ae.indeed.com/viewjob?jk=51e17b426578b858 |
| 17 | 🟡 GOOD FIT | WhiteCrow Research | Infrastructure Finance Analyst | Dubai, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4457338296 |
| 18 | 🟡 GOOD FIT | ACCA Careers | Senior Financial Analyst | Dubai, Dubai, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4454513219 |
| 19 | 🟡 GOOD FIT | Accor | Portfolio Revenue Analyst | Dubai, DU, AE | indeed | https://ae.indeed.com/viewjob?jk=26b08758f22acc02 |
| 20 | 🟡 GOOD FIT | Acwa | Quantity cost Analyst | Salary: Not specified | linkedin | https://www.linkedin.com/jobs/view/4450605034 |
| 21 | 🟡 GOOD FIT | DICETEK LLC | Jedox Techno-Functional Consultant – FP&A Production Support | Dubai, DU, AE | indeed | https://ae.indeed.com/viewjob?jk=f01526090ca2c3c5 |
| 22 | 🟡 GOOD FIT | Emirates Flight Catering | Senior Financial Analyst | Dubai, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4455831693 |
| 23 | 🟡 GOOD FIT | First Point Group | Financial Reporting Specialist | Dubai, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4452232158 |
| 24 | 🟡 GOOD FIT | Grand Millennium Al Wahda | Revenue Analyst | Abu Dhabi, AZ, AE | indeed | https://ae.indeed.com/viewjob?jk=8e4df687795faf16 |
| 25 | 🟡 GOOD FIT | Hilton | General Cashier & Cost Accountant - Waldorf Astoria Ras Al Khaimah | Ras Al Khaimah, Ras al-Khaimah, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4438671581 |
| 26 | 🟡 GOOD FIT | Human Resources Department of Ras Al Khaimah Government | Senior Budget Analyst | Ras al-Khaimah, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4446988156 |
| 27 | 🟡 GOOD FIT | JARRAH FOODSTUFF TRADING L.L.C. | Cost Accountant | Al-Ayn, AZ, AE | indeed | https://ae.indeed.com/viewjob?jk=110bbfdc69732fe7 |
| 28 | 🟡 GOOD FIT | M42 Health | Senior Finance Analyst | Abu Dhabi, Abu Dhabi Emirate, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4457106044 |
| 29 | 🟡 GOOD FIT | Marriott International | Cluster Revenue Analyst - The Ritz-Carlton Abu Dhabi Grand Canal | Abu Dhabi, AZ, AE | indeed | https://ae.indeed.com/viewjob?jk=07827e95629064ec |
| 30 | 🟡 GOOD FIT | Merz Aesthetics | Senior Financial Analyst – MENA | Salary: Not specified | linkedin | https://www.linkedin.com/jobs/view/4430688580 |
| 31 | 🟡 GOOD FIT | Midis Group | Senior Financial Analyst | Dubai, Dubai, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4441593711 |
| 32 | 🟡 GOOD FIT | National Food Products Company / NFPC Group | Senior Financial Analyst | Dubai, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4444124461 |
| 33 | 🟡 GOOD FIT | Royal Furniture Group | Cost Accountant | Ajman, AJ, AE | indeed | https://ae.indeed.com/viewjob?jk=076a7f512d906b19 |
| 34 | 🟡 GOOD FIT | Solution Team General Contracting | Cost Accountant | Abu Dhabi, AZ, AE | indeed | https://ae.indeed.com/viewjob?jk=01f5f5b29b70cda6 |
| 35 | 🟡 GOOD FIT | Spinneys | Cost Accountant | Dubai, Dubai, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4459194441 |
| 36 | 🟡 GOOD FIT | Tamim Chartered Accountant | Senior Financial Analyst | Dubai, DU, AE | indeed | https://ae.indeed.com/viewjob?jk=bbf61a88705a4367 |
| 37 | 🟡 GOOD FIT | Tariq Riaz | Finance & Cost Accountant | Abu Dhabi Emirate, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4457264375 |
| 38 | 🟡 GOOD FIT | The Ritz-Carlton Hotel Company, L.L.C. | Cluster Revenue Analyst - The Ritz-Carlton Abu Dhabi Grand Canal | Abu Dhabi, Abu Dhabi Emirate, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4456822408 |
| 39 | 🟡 GOOD FIT | Weatherford | Cost Accountant | Abu Dhabi, Abu Dhabi Emirate, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4432364494 |
| 40 | 🟡 GOOD FIT | Worley | Trainee Cost Analyst | Abu Dhabi, AZ, AE | indeed | https://ae.indeed.com/viewjob?jk=270080d841126922 |
| 41 | 🟡 GOOD FIT | edari | Senior Specialist - Financial reporting | Abu Dhabi Emirate, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4454504441 |
| 42 | 🟡 GOOD FIT | nan | Cost Accountant | Dubai, DU, AE | indeed | https://ae.indeed.com/viewjob?jk=115c3af614f43e71 |
| 43 | 🟠 STRETCH | AVI-SPL | Finance Manager | Dubai, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4449460926 |
| 44 | 🟠 STRETCH | Affle | Assistant Manager - Financial Planning & Analysis,Dubai | Dubai, Dubai, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4443261939 |
| 45 | 🟠 STRETCH | Agility | Senior Manager - FP&A and Value creation | Abu Dhabi, AZ, AE | indeed | https://ae.indeed.com/viewjob?jk=918220d31bfd77b0 |
| 46 | 🟠 STRETCH | Airalo | Principal Finance Business Partner - Networks | Dubai, Dubai, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4431252195 |
| 47 | 🟠 STRETCH | Al-Futtaim | FP&A Manager, Healthcare, HealthHub, Dubai | Dubai, Dubai, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4434986624 |
| 48 | 🟠 STRETCH | Al-Futtaim | Financial Planning and Analysis Manager | Dubai, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4451755006 |
| 49 | 🟠 STRETCH | Al Sharif Al Sheikh Trading Est. | Accountant – FP&A and Office Manager | Ajman, AJ, AE | indeed | https://ae.indeed.com/viewjob?jk=c728b22b4262a94c |
| 50 | 🟠 STRETCH | Americana Restaurants | Financial Planning and Analysis Manager | Sharjah Emirate, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4446632317 |
| 51 | 🟠 STRETCH | Avenue Hotel | Asst. Financial Controller | Dubai, DU, AE | indeed | https://ae.indeed.com/viewjob?jk=8bc199a21ff74b8f |
| 52 | 🟠 STRETCH | Druids | Commercial Finance Manager | Dubai, DU, AE | indeed | https://ae.indeed.com/viewjob?jk=feda3b25cd961bd2 |
| 53 | 🟠 STRETCH | Emarat - Emirates Petroleum Company P.J.S.C | Financial Controller | Dubai, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4456572445 |
| 54 | 🟠 STRETCH | Euro Systems | Group Finance Manager – Contracting & Construction | Al Quoz, DU, AE | indeed | https://ae.indeed.com/viewjob?jk=4d8d0a4c3607ca08 |
| 55 | 🟠 STRETCH | Euro Systems LLC | Finance Manager – Contracting & Construction | Al Quoz, DU, AE | indeed | https://ae.indeed.com/viewjob?jk=a45953a4848ca2a9 |
| 56 | 🟠 STRETCH | Every Where General Trading Co LLC | Production Cost Controller | Dubai, DU, AE | indeed | https://ae.indeed.com/viewjob?jk=d2f132e7b9f2a23b |
| 57 | 🟠 STRETCH | HAWK ENERGY LLC | Financial Controller | Dubai, DU, AE | indeed | https://ae.indeed.com/viewjob?jk=9567aa0459ad9773 |
| 58 | 🟠 STRETCH | Hayati® | Finance Manager | Dubai, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4447517664 |
| 59 | 🟠 STRETCH | Hays | Manager – Real Estate FP&A | Dubai, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4457230157 |
| 60 | 🟠 STRETCH | HiDe Cafe | HIDE CAFE – F&B Cost Controller | Ras al-Khaimah, RK, AE | indeed | https://ae.indeed.com/viewjob?jk=f42f46c3ea7647d8 |
| 61 | 🟠 STRETCH | Hintel Middle East | Finance Manager | Dubai, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4446575679 |
| 62 | 🟠 STRETCH | IFS | Senior FP&A Manager - Global ARR | Dubai, DU, AE | indeed | https://ae.indeed.com/viewjob?jk=bf2eae6bebb11604 |
| 63 | 🟠 STRETCH | JUSTLIFE | Financial Controller | Dubai, DU, AE | indeed | https://ae.indeed.com/viewjob?jk=bef5671880cd6c3d |
| 64 | 🟠 STRETCH | J S T LIMITED ELECTRONIC - L.L.C - O.P.C | Finance Manager / Senior Accountant | Abu Dhabi, AZ, AE | indeed | https://ae.indeed.com/viewjob?jk=90f66f47fd01e87b |
| 65 | 🟠 STRETCH | Keeta | Keeta Finance Business Partner | Dubai, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4457919062 |
| 66 | 🟠 STRETCH | Mövenpick Hotel Jumeirah Lakes Towers | Cluster Financial Controller | Dubai, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4446765259 |
| 67 | 🟠 STRETCH | Madison Pearl | Senior Finance Manager / DIFC | Dubai, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4456219700 |
| 68 | 🟠 STRETCH | Maison Samira Maatouk | F&B Cost Controller | Abu Dhabi, AZ, AE | indeed | https://ae.indeed.com/viewjob?jk=cab2f74fdea30e01 |
| 69 | 🟠 STRETCH | Mandarin Oriental | Cost Controller | Dubai, Dubai, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4455963729 |
| 70 | 🟠 STRETCH | Marriott International | Finance Executive- Cost Controller | Dubai, DU, AE | indeed | https://ae.indeed.com/viewjob?jk=73d91c030ba1dc48 |
| 71 | 🟠 STRETCH | Modon | Senior Manager - FP&A | Abu Dhabi Emirate, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4457901729 |
| 72 | 🟠 STRETCH | Modon | Senior Manager – Financial Planning & Analysis (FP&A) | Abu Dhabi Emirate, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4446042664 |
| 73 | 🟠 STRETCH | Muzna Food & Beverages LLC | Inventory and Cost Controller | Dubai, DU, AE | indeed | https://ae.indeed.com/viewjob?jk=e3daa34331583fde |
| 74 | 🟠 STRETCH | Pavilion Palace Hotel LLC | Financial Controller | Dubai, DU, AE | indeed | https://ae.indeed.com/viewjob?jk=f955fe44313c8ca3 |
| 75 | 🟠 STRETCH | PlaceUp | Finance Manager | Dubai, DU, AE | indeed | https://ae.indeed.com/viewjob?jk=d3a3a57250d892f0 |
| 76 | 🟠 STRETCH | Printerpix | Management Accountant - Financial Controller | Dubai, Dubai, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4449030600 |
| 77 | 🟠 STRETCH | RIKAS Hospitality Group | Financial Planning and Analysis Manager | Dubai, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4451201962 |
| 78 | 🟠 STRETCH | Radisson Hotel Group | Regional Financial Controller Northern Africa | Dubai, Dubai, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4443915948 |
| 79 | 🟠 STRETCH | Rightangled | Finance Manager | Dubai, DU, AE | indeed | https://ae.indeed.com/viewjob?jk=b851be37a897b0e8 |
| 80 | 🟠 STRETCH | SO/ Hotels & Resorts | Cost Controller | Ras al-Khaimah, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4440497113 |
| 81 | 🟠 STRETCH | STAR Services | Project Cost Controller | Sharjah, SH, AE | indeed | https://ae.indeed.com/viewjob?jk=98e8fb97ea073b27 |
| 82 | 🟠 STRETCH | Salt | Financial Controller | Abu Dhabi Emirate, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4450892242 |
| 83 | 🟠 STRETCH | Stella Stays | Financial Controller | Dubai, DU, AE | indeed | https://ae.indeed.com/viewjob?jk=bef04f922b25c899 |
| 84 | 🟠 STRETCH | The Meydan Hotel | Cost Controller | Dubai, Dubai, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4457745244 |
| 85 | 🟠 STRETCH | The National Insurance Company – Daman | Assistant Manager, Financial Planning and analysis | Abu Dhabi, Abu Dhabi Emirate, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4452807122 |
| 86 | 🟠 STRETCH | Wafi Group | Cost Controller | Dubai, United Arab Emirates | linkedin | https://www.linkedin.com/jobs/view/4440122598 |
| 87 | 🟠 STRETCH | Worley | Senior Cost Controller | Abu Dhabi, AZ, AE | indeed | https://ae.indeed.com/viewjob?jk=c7039a58c2299d7a |
| 88 | 🟠 STRETCH | corner villa cafe | Cost Controller | Ajman, AJ, AE | indeed | https://ae.indeed.com/viewjob?jk=35468135aa85363f |
| 89 | 🟠 STRETCH | imediaop | F&B Cost Controller | Abu Dhabi, AZ, AE | indeed | https://ae.indeed.com/viewjob?jk=a7b49775baa9beb5 |
| 90 | 🟠 STRETCH | nan | Accounts & Finance Manager | Dubai, DU, AE | indeed | https://ae.indeed.com/viewjob?jk=3651ec0fce083eb6 |
| 91 | 🟠 STRETCH | nan | Finance Manager | Dubai, DU, AE | indeed | https://ae.indeed.com/viewjob?jk=0967f3625f3e5db1 |
## RESOLVED — Naukrigulf FA batch (full JDs fetched, 2026-08-28)

Full Naukrigulf FA search re-scanned (125 listings across 5 pages), fit-filtered and deduped vs the archive. **10 net-new apply-ready JDs fetched with verbatim descriptions and saved to `jds/`:**

| Fit | Company | Role |
|---|---|---|
| STRONG | Confidential Company | Financial Analyst - Junior (2-3 yrs) |
| GOOD | Confidential Company | Financial Analyst |
| GOOD | YAS PARTNER L.L.C-FZ | Financial Analyst |
| GOOD | Aspen Holdings | Commercial Finance Analyst |
| GOOD | TotalEnergies | VIE - Financial Analyst (Controlling, Abu Dhabi) |
| GOOD | Al Kabeer Group | Financial Planning Analyst (Sales Business Partnering) |
| STRETCH | Al Futtaim Private Company | Manager FP&A (Jebel Ali) |
| STRETCH | Confidential (Giftery) | Finance Manager (digital commerce, 2-3 yrs) |
| STRETCH | Sheikh Shakhbout Medical City | Senior Financial Analyst - Business Support & Analytics |
| STRETCH | Client of Mark Williams | Senior Finance Analyst (Financial Services, treasury-leaning) |

**Skipped from the queue (not apply-ready):** Confidential FP&A Manager (7+ yrs), Ghayn Capital Finance Manager (8-10 yrs), Talents Tide FP&R Analyst (UAE-National only), Talents Tide Junior Finance Officer (AP/AR clerical, PNG posting), AI Acquisition Finance Manager (5-10 yrs, Jan posting). **Archive dups skipped:** Bahmani, WSP, Client of Ladwig, NEP Group, Huda Beauty, Sundus, Midis, Al Futtaim Senior FA, Al Futtaim FP&A Manager Healthcare.

## ADJACENT-TITLE BATCH — 2026-08-28 (Indeed sweep, user-approved adjacent titles)

**+224 additional net-new apply-ready JDs saved to jds/ (after clerical/junior junk trim).**
Today's total: 315 net-new · Archive total: 432 JDs. Split: ~61 core finance-analyst/FP&A/planning roles + ~254 adjacent (accountant/finance-officer/cost-accountant).

### Priority-apply — core finance-analyst / FP&A / planning roles from today (65):

| Fit | Company | Role | URL |
|---|---|---|---|
| ❌ NOT SUITABLE | 3C METAL | (VIE - Volontariat International en Entreprise) - Junior Financial Controller F/M | https://ae.indeed.com/viewjob?jk=b9bbdbfc483dd8b7 |
| 🟡 GOOD FIT | Aspen Pharma Group | Commercial Finance Analyst - Europe & Middle East | https://www.linkedin.com/jobs/view/4459003771 |
| ❌ NOT SUITABLE | Bukhatir Education Advancement & Management International | FP&A Analyst | https://ae.indeed.com/viewjob?jk=52d2d91cdf988d6c |
| ❌ NOT SUITABLE | Gulftainer | Financial Planning Analyst | https://www.linkedin.com/jobs/view/4443699157 |
| ❌ NOT SUITABLE | Hire Rightt - Executive Search & HR Advisory | Financial Analyst - Emarati Talent. | https://www.linkedin.com/jobs/view/4457699840 |
| ✅ STRONG FIT | MENA Careers | Financial Analyst | https://www.linkedin.com/jobs/view/4457736787 |
| ❌ NOT SUITABLE | PCS Gulf | Project Financial Analyst | https://www.linkedin.com/jobs/view/4444746574 |
| ❌ NOT SUITABLE | Rakbank | Financial Analyst | https://www.linkedin.com/jobs/view/4436751960 |
| ❌ NOT SUITABLE | Rakbank | Financial Analyst - Financial Planning & Analysis | https://www.linkedin.com/jobs/view/4441452471 |
| 🟡 GOOD FIT | STAR Services | Budget Analyst | https://ae.indeed.com/viewjob?jk=af3a7f589feea211 |
| 🟡 GOOD FIT | STAR Services | Sr.Financial Analyst | https://ae.indeed.com/viewjob?jk=9b546f3b34840122 |
| ❌ NOT SUITABLE | Shamal Holding | Associate - Financial Reporting | https://www.linkedin.com/jobs/view/4456242086 |
| ❌ NOT SUITABLE | Shamal LLC | Associate - Financial Reporting | https://ae.indeed.com/viewjob?jk=97867accd5b10614 |
| 🟡 GOOD FIT | WhiteCrow Research | Infrastructure Finance Analyst | https://www.linkedin.com/jobs/view/4457338296 |
| ❌ NOT SUITABLE | مجموعة الطاير | Finance Analyst - Retail Finance - Dubai | https://ae.indeed.com/viewjob?jk=18a689b7a1730655 |
| 🟡 GOOD FIT | ACCA Careers | Senior Financial Analyst | https://www.linkedin.com/jobs/view/4454513219 |
| 🟡 GOOD FIT | Accor | Portfolio Revenue Analyst | https://ae.indeed.com/viewjob?jk=26b08758f22acc02 |
| 🟡 GOOD FIT | Acwa | Quantity cost Analyst | https://www.linkedin.com/jobs/view/4450605034 |
| 🟡 GOOD FIT | BlackStone eIT | Senior Oracle Fusion Business Analyst | https://ae.indeed.com/viewjob?jk=59083e1af92849ca |
| 🟡 GOOD FIT | DICETEK LLC | Business Analyst | https://ae.indeed.com/viewjob?jk=6e1bce386e4cc0ea |
| 🟡 GOOD FIT | DICETEK LLC | Business Analyst-Retail Banking / Corporate Banking | https://ae.indeed.com/viewjob?jk=4748958adddcae9e |
| 🟡 GOOD FIT | DICETEK LLC | Jedox Techno-Functional Consultant – FP&A Production Support | https://ae.indeed.com/viewjob?jk=f01526090ca2c3c5 |
| 🟡 GOOD FIT | DICETEK LLC | Sr. Business Analyst | https://ae.indeed.com/viewjob?jk=aa248907ff906774 |
| 🟡 GOOD FIT | Emirates Flight Catering | Senior Financial Analyst | https://www.linkedin.com/jobs/view/4455831693 |
| 🟡 GOOD FIT | First Point Group | Financial Reporting Specialist | https://www.linkedin.com/jobs/view/4452232158 |
| 🟡 GOOD FIT | Grand Millennium Al Wahda | Revenue Analyst | https://ae.indeed.com/viewjob?jk=8e4df687795faf16 |
| 🟡 GOOD FIT | Human Resources Department of Ras Al Khaimah Government | Senior Budget Analyst | https://www.linkedin.com/jobs/view/4446988156 |
| 🟡 GOOD FIT | INNOVATION WORLDWIDE DMCC | Compliance / Finance Officer | https://ae.indeed.com/viewjob?jk=575220c65dd50407 |
| 🟡 GOOD FIT | IPT Energy | Finance Officer | https://ae.indeed.com/viewjob?jk=fff0ccedb319b6b2 |
| 🟡 GOOD FIT | M42 Health | Senior Finance Analyst | https://www.linkedin.com/jobs/view/4457106044 |
| 🟡 GOOD FIT | Marriott International | Cluster Revenue Analyst - The Ritz-Carlton Abu Dhabi Grand Canal | https://ae.indeed.com/viewjob?jk=07827e95629064ec |
| 🟡 GOOD FIT | Merz Aesthetics | Senior Financial Analyst – MENA | https://www.linkedin.com/jobs/view/4430688580 |
| 🟡 GOOD FIT | Midis Group | Senior Financial Analyst | https://www.linkedin.com/jobs/view/4441593711 |
| 🟡 GOOD FIT | National Food Products Company / NFPC Group | Senior Financial Analyst | https://www.linkedin.com/jobs/view/4444124461 |
| 🟡 GOOD FIT | STAR Services | Finance Officer | https://ae.indeed.com/viewjob?jk=31ff5baa39d6ce8f |
| 🟡 GOOD FIT | Sener | Finance Officer - KSA | https://ae.indeed.com/viewjob?jk=c41005d8b3dba70e |
| 🟡 GOOD FIT | Tamim Chartered Accountant | Senior Financial Analyst | https://ae.indeed.com/viewjob?jk=bbf61a88705a4367 |
| 🟡 GOOD FIT | The Ritz-Carlton Hotel Company, L.L.C. | Cluster Revenue Analyst - The Ritz-Carlton Abu Dhabi Grand Canal | https://www.linkedin.com/jobs/view/4456822408 |
| 🟡 GOOD FIT | Worley | Trainee Cost Analyst | https://ae.indeed.com/viewjob?jk=270080d841126922 |
| 🟡 GOOD FIT | edari | Senior Specialist - Financial reporting | https://www.linkedin.com/jobs/view/4454504441 |
| 🟠 STRETCH | Affle | Assistant Manager - Financial Planning & Analysis,Dubai | https://www.linkedin.com/jobs/view/4443261939 |
| 🟠 STRETCH | Agility | Senior Manager - FP&A and Value creation | https://ae.indeed.com/viewjob?jk=918220d31bfd77b0 |
| 🟠 STRETCH | Airalo | Principal Finance Business Partner - Networks | https://www.linkedin.com/jobs/view/4431252195 |
| 🟠 STRETCH | Al-Futtaim | FP&A Manager, Healthcare, HealthHub, Dubai | https://www.linkedin.com/jobs/view/4434986624 |
| 🟠 STRETCH | Al-Futtaim | Financial Planning and Analysis Manager | https://www.linkedin.com/jobs/view/4451755006 |
| 🟠 STRETCH | Al Sharif Al Sheikh Trading Est. | Accountant – FP&A and Office Manager | https://ae.indeed.com/viewjob?jk=c728b22b4262a94c |
| 🟠 STRETCH | Americana Restaurants | Financial Planning and Analysis Manager | https://www.linkedin.com/jobs/view/4446632317 |
| 🟠 STRETCH | Avenue Hotel | Asst. Financial Controller | https://ae.indeed.com/viewjob?jk=8bc199a21ff74b8f |
| 🟠 STRETCH | Druids | Commercial Finance Manager | https://ae.indeed.com/viewjob?jk=feda3b25cd961bd2 |
| 🟠 STRETCH | Emarat - Emirates Petroleum Company P.J.S.C | Financial Controller | https://www.linkedin.com/jobs/view/4456572445 |
| 🟠 STRETCH | HAWK ENERGY LLC | Financial Controller | https://ae.indeed.com/viewjob?jk=9567aa0459ad9773 |
| 🟠 STRETCH | Hays | Manager – Real Estate FP&A | https://www.linkedin.com/jobs/view/4457230157 |
| 🟠 STRETCH | IFS | Senior FP&A Manager - Global ARR | https://ae.indeed.com/viewjob?jk=bf2eae6bebb11604 |
| 🟠 STRETCH | JUSTLIFE | Financial Controller | https://ae.indeed.com/viewjob?jk=bef5671880cd6c3d |
| 🟠 STRETCH | Keeta | Keeta Finance Business Partner | https://www.linkedin.com/jobs/view/4457919062 |
| 🟠 STRETCH | Mövenpick Hotel Jumeirah Lakes Towers | Cluster Financial Controller | https://www.linkedin.com/jobs/view/4446765259 |
| 🟠 STRETCH | Modon | Senior Manager - FP&A | https://www.linkedin.com/jobs/view/4457901729 |
| 🟠 STRETCH | Modon | Senior Manager – Financial Planning & Analysis (FP&A) | https://www.linkedin.com/jobs/view/4446042664 |
| 🟠 STRETCH | Pavilion Palace Hotel LLC | Financial Controller | https://ae.indeed.com/viewjob?jk=f955fe44313c8ca3 |
| 🟠 STRETCH | Printerpix | Management Accountant - Financial Controller | https://www.linkedin.com/jobs/view/4449030600 |
| 🟠 STRETCH | RIKAS Hospitality Group | Financial Planning and Analysis Manager | https://www.linkedin.com/jobs/view/4451201962 |
| 🟠 STRETCH | Radisson Hotel Group | Regional Financial Controller Northern Africa | https://www.linkedin.com/jobs/view/4443915948 |
| 🟠 STRETCH | Salt | Financial Controller | https://www.linkedin.com/jobs/view/4450892242 |
| 🟠 STRETCH | Stella Stays | Financial Controller | https://ae.indeed.com/viewjob?jk=bef04f922b25c899 |
| 🟠 STRETCH | The National Insurance Company – Daman | Assistant Manager, Financial Planning and analysis | https://www.linkedin.com/jobs/view/4452807122 |

*The ~254 adjacent accountant/finance-officer roles are all saved in `jds/` (dated 2026-08-28) for high-volume Easy-Apply. Not listed here individually to keep this tracker readable.*

## GULFTALENT DEEP-FETCH — 2026-08-28

**35 net-new apply-ready JDs fetched (verbatim) from GulfTalent** — 95 finance-title listings scanned, fit-filtered, deduped vs archive. Saved to `jds/`.

| Fit | Company | Role | URL |
|---|---|---|---|
| ✅ STRONG FIT | WorleyParsons | Trainee Cost Analyst | https://www.gulftalent.com/uae/jobs/trainee-cost-analyst-625793 |
| 🟡 GOOD FIT | Adcourt | Outsource Accountant | https://www.gulftalent.com/uae/jobs/outsource-accountant-624186 |
| 🟡 GOOD FIT | Lexin | General Accountant | https://www.gulftalent.com/uae/jobs/general-accountant-615746 |
| 🟡 GOOD FIT | Al Futtaim Group | Financial Analyst | https://www.gulftalent.com/uae/jobs/financial-analyst-592038 |
| 🟡 GOOD FIT | RTC | Accountant F B | https://www.gulftalent.com/uae/jobs/accountant-f-b-619281 |
| 🟡 GOOD FIT | Talent Bridge HR Consultancy | Accountant | https://www.gulftalent.com/uae/jobs/accountant-618189 |
| 🟡 GOOD FIT | Michael Page | Accountant | https://www.gulftalent.com/uae/jobs/accountant-623736 |
| 🟡 GOOD FIT | Kershaw Leonard | Accountant Family Office | https://www.gulftalent.com/uae/jobs/accountant-family-office-618160 |
| 🟡 GOOD FIT | RTC | Accountant | https://www.gulftalent.com/uae/jobs/accountant-614857 |
| 🟡 GOOD FIT | Al Tayer Group | Finance Analyst | https://www.gulftalent.com/uae/jobs/finance-analyst-624537 |
| 🟡 GOOD FIT | Valida Group | Accountant Client Advisory Support | https://www.gulftalent.com/uae/jobs/accountant-client-advisory-support-623727 |
| 🟡 GOOD FIT | Global Corporation | Corporate Finance Analyst | https://www.gulftalent.com/uae/jobs/corporate-finance-analyst-622305 |
| 🟡 GOOD FIT | Paw Revolution | Manufacturing Accountant | https://www.gulftalent.com/uae/jobs/manufacturing-accountant-624185 |
| 🟡 GOOD FIT | Global Corporation | Cost Management Accountant | https://www.gulftalent.com/uae/jobs/cost-management-accountant-602124 |
| 🟡 GOOD FIT | Abdelrahman Almaazmi Advocates and Legal Consultants | Accountant | https://www.gulftalent.com/uae/jobs/accountant-611439 |
| 🟡 GOOD FIT | RTC | Accountant General | https://www.gulftalent.com/uae/jobs/accountant-general-607543 |
| 🟡 GOOD FIT | Ourshopee.com | Chartered Accountant | https://www.gulftalent.com/uae/jobs/chartered-accountant-621751 |
| 🟡 GOOD FIT | International Vision Investments | Accountant | https://www.gulftalent.com/uae/jobs/accountant-618180 |
| 🟠 STRETCH | Inspire Selection | Finance Business Partner | https://www.gulftalent.com/uae/jobs/finance-business-partner-620446 |
| 🟠 STRETCH | Marriott International | Multi Property Finance Manager | https://www.gulftalent.com/uae/jobs/multi-property-finance-manager-607756 |
| 🟠 STRETCH | Global Corporation | Senior Financial Analyst | https://www.gulftalent.com/uae/jobs/senior-financial-analyst-604842 |
| 🟠 STRETCH | Marriott International | Finance Manager | https://www.gulftalent.com/uae/jobs/finance-manager-606794 |
| 🟠 STRETCH | Hilton Luxor Resort & Spa | Finance Manager | https://www.gulftalent.com/uae/jobs/finance-manager-612604 |
| 🟠 STRETCH | Ziva | Senior Cost Accountant | https://www.gulftalent.com/uae/jobs/senior-cost-accountant-620875 |
| 🟠 STRETCH | Michael Page | Finance Manager | https://www.gulftalent.com/uae/jobs/finance-manager-616235 |
| 🟠 STRETCH | SOHO Development | Senior Accountant | https://www.gulftalent.com/uae/jobs/senior-accountant-607680 |
| 🟠 STRETCH | Talent Bridge HR Consultancy | Finance Manager | https://www.gulftalent.com/uae/jobs/finance-manager-593705 |
| 🟠 STRETCH | ADNOC | Senior Financial Analyst | https://www.gulftalent.com/uae/jobs/senior-financial-analyst-624221 |
| 🟠 STRETCH | The Talents Nation | Senior Accountant Client Onboarding | https://www.gulftalent.com/uae/jobs/senior-accountant-client-onboarding-597953 |
| 🟠 STRETCH | Chalhoub Group | Finance Manager | https://www.gulftalent.com/uae/jobs/finance-manager-614448 |
| 🟠 STRETCH | RTC | Finance Manager Agribusiness | https://www.gulftalent.com/uae/jobs/finance-manager-agribusiness-611481 |
| 🟠 STRETCH | Kershaw Leonard | Senior Accountant Brokerage And Family Office | https://www.gulftalent.com/uae/jobs/senior-accountant-brokerage-and-family-office-592308 |
| 🟠 STRETCH | Leocor Advisory | Finance Manager | https://www.gulftalent.com/uae/jobs/finance-manager-600234 |
| 🟠 STRETCH | MAG Group Holding | Financial Planning And Analysis Manager | https://www.gulftalent.com/uae/jobs/financial-planning-and-analysis-manager-620419 |
| 🟠 STRETCH | Crazy Pets | Senior Accountant | https://www.gulftalent.com/uae/jobs/senior-accountant-604159 |
---

## BATCH SESSION 22 — 2026-09-04 (jobspy Indeed+LinkedIn + Naukrigulf browser harvest)

**Sources:** Indeed (full sweep, 38 search terms × 4 UAE cities), LinkedIn (6 FP&A terms), Naukrigulf (6 search terms, 229 unique records after dedup)
**Net-new keepers today:** 280 JDs (25 ✅ STRONG + 183 🟡 GOOD + 72 🟠 STRETCH) — after removing 26 slippage/dups
**Total archive:** 737 JDs

### ✅ STRONG FIT — Apply First (today's batch highlights)

| Company | Role | URL |
|---|---|---|
| Chalhoub Group | FP&A Associate I | https://www.naukrigulf.com/fp-a-associate-i-jobs-in-dubai-uae-in-chalhoub-group-2-to-7-years-n-cd-10003174-jid-190826500656 |
| Eaton | FP&A Analyst | https://www.naukrigulf.com/fp-a-analyst-jobs-in-uae-in-eaton-3-to-5-years-n-cd-10000265-jid-170726500853 |
| NEP Group | Commercial Finance Analyst | https://www.naukrigulf.com/commercial-finance-analyst-jobs-in-dubai-uae-in-nep-group-3-to-5-years-n-cd-40002162-jid-070726501946 |
| Aspen Holdings | Commercial Finance Analyst | https://www.naukrigulf.com/commercial-finance-analyst-jobs-in-dubai-uae-in-aspen-holdings-4-to-5-years-n-cd-10005001-jid-030926500912 |
| Elliott Company (Abu Dhabi) | Financial Analyst | https://www.naukrigulf.com/financial-analyst-jobs-in-abu-dhabi-uae-in-elliott-company-4-to-6-years-n-cd-10001012-jid-030926500817 |
| Client of Michael Page | FP&A Analyst | https://www.naukrigulf.com/fp-a-analyst-jobs-in-uae-in-client-of-michael-page-4-to-9-years-n-cd-10050002-jid-030926500293 |
| Huda Beauty | Finance Analyst | https://www.naukrigulf.com/finance-analyst-jobs-in-uae-in-huda-beauty-5-to-10-years-n-cd-10001177-jid-060826501004 |
| MishiPay | Finance Associate | https://www.naukrigulf.com/finance-associate-jobs-in-dubai-uae-in-mishipay-2-to-4-years-n-cd-10009780-jid-160726501133 |
| Bukhatir (BEAM) | FP&A Analyst | Archive |
| GBM | Financial Analyst | Archive |

**Note:** Many of these are Naukrigulf-only listings not visible via Indeed/LinkedIn — apply directly via each Naukrigulf URL.

### New filter improvements this session
- Added to HARD_JUNK: `(MALE)` / `(FEMALE)` title suffix, `front office` cum-account, unpaid intern, Papua New Guinea, Tagalog, Tamil, French-speaking
- Ran `--all` on archive: 0 removals (archive clean)

