from resume_utils import *

def build():
    """
    Accountant-fallback master resume (Track B). Added 2026-12-02.
    Use for Accountant / Senior / Management / Cost Accountant, Finance Officer, Accounts Executive.
    Output: resumes/Muhammed_Ashnad_Accountant_Resume.pdf
    Source: resumes/Muhammed_Ashnad_Accountant_Resume.md
    Content is a re-ordering of the master resume for accounting roles. No new claims.
    """
    story = []
    story += header(
        "Accountant  |  Month-End Close, Reconciliation &amp; Reporting  |  "
        "M.Sc. Financial Economics  |  Ex-EY  |  Dubai"
    )

    story.extend(section("Professional Summary"))
    story.append(Paragraph(
        "Accountant with an M.Sc. in Financial Economics and Big Four experience at Ernst &amp; Young, "
        "currently running month-end close, reconciliations and AP/AR across 475 accounts at Promotech "
        "Advertising, Dubai. Led the company's migration from Tally to Odoo and supports the annual IFRS "
        "audit. Looking for an Accountant, Senior Accountant or Management Accountant role with an "
        "established UAE employer. Pursuing CMA (US).",
        BODY
    ))

    story.extend(section("Core Competencies"))
    for lbl, content in [
        ("Accounting &amp; Close",
         "Month-End Close  ·  Account Reconciliation  ·  Ledger Review  ·  AP/AR Management  ·  "
         "Statements of Account  ·  Cash Position Monitoring  ·  Audit Support (IFRS)  ·  "
         "Discrepancy Investigation"),
        ("Reporting &amp; Analysis",
         "Management Reporting  ·  P&amp;L Analysis  ·  Variance Analysis  ·  "
         "Financial Statement Analysis  ·  Budgeting &amp; Forecasting"),
        ("Systems &amp; Tools",
         "Odoo ERP  ·  Tally ERP  ·  Advanced Excel (Power Query, Pivot Tables)  ·  Power BI  ·  SQL  ·  Python"),
    ]:
        story.append(Paragraph(lbl, SKLBL))
        story.append(Paragraph(content, SKBDY))

    story.extend(section("Professional Experience"))
    story.extend(job("Promotech Advertising", "Dubai, UAE", "Accounts and Operations Executive", "Feb 2025 – Present"))
    story.append(Paragraph("Accounting &amp; Month-End Close", SUB))
    story.append(b("Run month-end close: account reconciliations, ledger reviews and pre/post-closing checks; "
                   "clear open items and discrepancies before the close date each month."))
    story.append(b("Manage AP/AR across 475 active accounts (319 suppliers, 156 clients); review Statements of "
                   "Account, investigate discrepancies and follow up on outstanding balances."))
    story.append(b("Process 1,000+ payment transactions a year with full supporting documentation; monitor "
                   "cash position and support supplier payment scheduling."))
    story.append(b("Support the IFRS-compliant annual audit (Kreston Menon Chartered Accountants) with "
                   "audit-ready documentation and timely issue resolution."))
    story.append(b("Prepare monthly financial reports and management summaries for the CEO covering revenue, "
                   "gross margin and cost variances."))
    story.append(Paragraph("Finance Systems &amp; Controls", SUB))
    story.append(b("Led the ERP migration from Tally to Odoo: data validation, inventory database cleansing, "
                   "master data review and co-ordination from planning through go-live."))
    story.append(b("Rebuilt a finance function that had no filing system, scattered records and missing "
                   "documentation; document retrieval fell from days to minutes."))
    story.append(b("Co-ordinate with ERP partners on system support, data reconciliations and updates."))
    story.append(Spacer(1, 4))

    story.extend(job("Ernst &amp; Young (EY)", "Bangalore, India", "Tax Analyst", "Nov 2023 – May 2024"))
    story += ey_tax_analyst_bullets()
    story.append(b("Co-ordinated with EY U.S. teams across time zones to support timely completion of "
                   "financial and documentation requirements under strict deadlines."))

    story.extend(section("Internship Experience"))
    story.extend(job("BB Advisory", "Bangalore, India", "Financial Analyst Intern", "Jan 2023"))
    story.append(b("Assisted in preparing financial analysis reports and valuation models for client engagements."))
    story.append(b("Reviewed financial data and compliance-related documentation to address relevant stakeholder requirements."))
    story.append(b("Supported financial research and contributed to structured, client-ready financial reporting."))
    story.append(Spacer(1, 4))
    story.extend(job("Ernst &amp; Young (EY)", "Bangalore, India", "US Tax Intern", "Jan – Apr 2023"))
    story += ey_intern_bullets()

    story.extend(section("Projects"))
    story += proj_row(
        "Personal Financial Data Analytics System", "2024 – Present",
        "Personal project: end-to-end financial data pipeline in Python, with automated ingestion from "
        "live market data APIs, structured storage and reporting outputs."
    )

    story += education_section()

    story.extend(section("Certifications &amp; Professional Development"))
    for c in [
        "CMA (US), in progress",
        "Bloomberg Market Concepts, Bloomberg LP",
        "ESG Certificate, Bloomberg LP",
        "Financial Reporting, University of Illinois",
        "Economics of Money and Banking, Columbia University",
        "Bloomberg &amp; NSMART Certification, IIM Bengaluru",
        "Applied Econometrics, Dr. BR Ambedkar School of Economics",
    ]:
        story.append(cert_line(c))

    build_pdf(story, "/Users/ashnad/my_career/resumes/Muhammed_Ashnad_Accountant_Resume.pdf")
