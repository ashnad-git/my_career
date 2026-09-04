from resume_utils import *

def build():
    """
    Tailored for: MishiPay — Finance Associate (retail technology / scale-up, Dubai)
    URL: https://www.naukrigulf.com/finance-associate-jobs-in-dubai-uae-in-mishipay-2-to-4-years-n-cd-10009780-jid-160726501133
    Output: resumes/Muhammed_Ashnad_MishiPay_FinanceAssociate.pdf
    Fit: STRONG — 2-4 yrs finance ops/accounting, Any Nationality, no hard gate.
    Process-improvement/automation emphasis matches ERP rebuild + Python (kept as differentiator).
    """
    story = []
    story += header(
        "Finance Operations &amp; Reporting  |  Process Improvement &amp; Automation  |  "
        "Commercial Finance Support  |  M.Sc. Financial Economics  |  Ex-EY  |  Dubai"
    )

    story.extend(section("Professional Summary"))
    story.append(Paragraph(
        "Finance professional with M.Sc. Financial Economics and Big Four experience at Ernst &amp; Young, "
        "running month-end close, management accounts, and operational finance at Promotech Advertising in "
        "Dubai, a fast-paced business where I rebuilt the finance function and its processes from scratch. "
        "Strong on the operational and commercial side of finance, not just the accounting: reconciliations, "
        "management reporting, payment flows, and process improvement through ERP migration and Python "
        "automation. Applying for the Finance Associate role at MishiPay to support close, compliance, "
        "commercial finance, and scalable finance processes in a retail-technology scale-up. Strong "
        "accounting background; pursuing CMA (US).",
        BODY
    ))

    story.extend(section("Core Competencies"))
    for lbl, content in [
        ("Finance Operations &amp; Reporting",
         "Month-End Close  ·  Journals &amp; Reconciliations  ·  Management Accounts  ·  "
         "Board Packs &amp; Quarterly Reporting  ·  Payment Flow Reconciliations  ·  "
         "Audit Preparation  ·  Compliance Support"),
        ("Process Improvement &amp; Automation",
         "Finance Process Design  ·  Scalable Controls  ·  ERP Implementation &amp; Migration  ·  "
         "Workflow Automation (Python)  ·  Cloud-based Accounting (Odoo)"),
        ("Commercial &amp; Analytical",
         "Financial Modelling  ·  KPI Tracking &amp; Performance Analysis  ·  Cost &amp; Revenue Analysis  ·  "
         "Variance Analysis  ·  Stakeholder Communication (internal &amp; external)"),
        ("Technical Tools",
         "Advanced Excel &amp; Google Sheets  ·  Odoo ERP (cloud)  ·  Tally ERP  ·  Power BI  ·  Python"),
    ]:
        story.append(Paragraph(lbl, SKLBL))
        story.append(Paragraph(content, SKBDY))

    story.extend(section("Professional Experience"))
    story.extend(job("Promotech Advertising", "Dubai, UAE", "Accounts and Operations Executive", "Feb 2025 – Present"))
    story.append(Paragraph("Close, Reporting &amp; Operational Finance", SUB))
    story.append(b("Run the monthly close and management accounts: journals, account reconciliations, ledger "
                   "reviews, pre/post-closing checks, and discrepancy clearance across all accounts before close "
                   "date each month."))
    story.append(b("Prepare monthly management reports and performance packs for the CEO covering revenue, gross "
                   "margin, cost variances, and KPIs, with written commentary; equivalent to board and quarterly "
                   "reporting inputs."))
    story.append(b("Manage payment flows and AP/AR across 475 active accounts (319 suppliers, 156 clients); "
                   "reconcile payment transactions, monitor cash position, and schedule supplier payments."))
    story.append(b("Coordinate with external partners including auditors and ERP consultants; support "
                   "IFRS-compliant annual audit (Kreston Menon Chartered Accountants) with audit-ready "
                   "documentation."))
    story.append(Paragraph("Process Improvement &amp; Automation", SUB))
    story.append(b("Took over a finance function with no filing or documentation and rebuilt it into scalable, "
                   "repeatable processes and controls, cutting document retrieval from days to minutes."))
    story.append(b("Led full ERP migration from Tally to Odoo, a cloud-based accounting platform: data "
                   "validation, master data cleansing, and cross-team co-ordination through go-live, improving "
                   "reporting accuracy and turnaround."))
    story.append(b("Build Python automation for data ingestion, processing, and reporting, increasing "
                   "operational efficiency and reducing manual work."))
    story.append(Spacer(1, 4))

    story.extend(job("Ernst &amp; Young (EY)", "Bangalore, India", "Tax Analyst", "Nov 2023 – May 2024"))
    story.append(b("Supported client compliance and statutory filing workstreams; prepared and reviewed filings "
                   "and maintained audit-ready documentation under strict deadlines."))
    story.append(b("Conducted financial analysis and review of client financial statements and supporting "
                   "records; identified discrepancies, investigated root causes, and co-ordinated resolution."))
    story.append(b("Reconciled financial data across multiple sources, ensuring accuracy and consistency across "
                   "reporting outputs."))
    story.append(b("Co-ordinated with EY U.S. teams and external stakeholders across time zones to deliver "
                   "workstreams on time."))

    story.extend(section("Projects"))
    for title, dates, desc in [
        ("FP&amp;A Financial Model (Excel)", "In progress — 2026",
         "Driver-based model covering revenue and cost forecasting, budgeting, variance analysis, and KPI "
         "tracking with scenario/sensitivity tabs; demonstrates financial modelling and performance analysis "
         "using UAE sector financial data."),
        ("Financial Data Analytics Platform (Python)", "2024 – Present",
         "End-to-end financial data pipeline: automated ingestion from multiple live data sources, processing, "
         "structured storage, and analytical reporting outputs. Evidence of building automation to increase "
         "finance operational efficiency."),
    ]:
        story += proj_row(title, dates, desc)

    story += education_section()

    story.extend(section("Certifications &amp; Professional Development"))
    for c in [
        "CMA (US) — In Progress",
        "Bloomberg Market Concepts — Bloomberg LP",
        "Financial Reporting — University of Illinois",
        "Economics of Money and Banking — Columbia University",
    ]:
        story.append(cert_line(c))

    build_pdf(story, "/Users/ashnad/my_career/resumes/Muhammed_Ashnad_MishiPay_FinanceAssociate.pdf")
