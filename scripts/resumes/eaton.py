from resume_utils import *

def build():
    """
    Tailored for: Eaton — FP&A Analyst (manufacturing finance, E33 plant, Dubai)
    URL: https://www.linkedin.com/jobs/view/4438724370
    Output: resumes/Muhammed_Ashnad_Eaton_FPnA_Analyst.pdf
    Fit: STRETCH — SAP required, 2yr manufacturing mandatory. No false claims;
    operational/cost-finance framing + honest ERP-to-SAP transferability.
    """
    story = []
    story += header(
        "Financial Planning &amp; Analysis  |  Operational &amp; Cost Finance  |  "
        "Management Reporting  |  M.Sc. Financial Economics  |  Ex-EY  |  Dubai"
    )

    story.extend(section("Professional Summary"))
    story.append(Paragraph(
        "Finance professional with M.Sc. Financial Economics and Big Four experience at Ernst &amp; Young, "
        "currently running operational finance, month-end close, and management reporting at Promotech "
        "Advertising in Dubai. Background covers financial planning support, cost and variance analysis, "
        "inventory and ERP-based reporting, and cross-functional co-ordination with operations and external "
        "partners. Seeking to bring this operational-finance foundation to Eaton's FP&amp;A Analyst role, "
        "partnering with operations, supply chain, and accounting to turn plant and cost data into performance "
        "insight. Pursuing CMA (US), with a study focus on cost management and performance measurement.",
        BODY
    ))

    story.extend(section("Core Competencies"))
    for lbl, content in [
        ("Planning &amp; Analysis",
         "Financial Planning Support  ·  Forecasting  ·  Variance Analysis (Actual vs Budget vs Prior)  ·  "
         "Cost Analysis  ·  Management Reporting  ·  KPI Tracking  ·  Working Capital Monitoring"),
        ("Operational Finance",
         "Month-End Close  ·  Inventory &amp; Master Data Review  ·  Cost Variance Tracking  ·  "
         "Continuous Improvement  ·  Internal Controls &amp; Audit Support  ·  "
         "Cross-Functional Partnering (Operations, Procurement, External Partners)"),
        ("Technical Tools",
         "Advanced Excel (Power Query, Pivot Tables, Financial Models)  ·  "
         "ERP-based Reporting (Odoo, Tally; adaptable to SAP)  ·  Power BI (Dashboards)  ·  "
         "Microsoft PowerPoint"),
    ]:
        story.append(Paragraph(lbl, SKLBL))
        story.append(Paragraph(content, SKBDY))

    story.extend(section("Professional Experience"))
    story.extend(job("Promotech Advertising", "Dubai, UAE", "Accounts and Operations Executive", "Feb 2025 – Present"))
    story.append(Paragraph("Operational Finance &amp; Cost Analysis", SUB))
    story.append(b("Prepare monthly management reports and performance packs for the CEO covering revenue, gross "
                   "margin, and operating cost variances against prior periods, with written commentary explaining "
                   "the drivers."))
    story.append(b("Track operating costs against expectations across cost categories; investigate variances and "
                   "flag areas for corrective action, supporting cost-control and efficiency decisions."))
    story.append(b("Run month-end close: account reconciliations, ledger reviews, pre/post-closing checks, and "
                   "discrepancy clearance across all accounts before close date each month."))
    story.append(b("Monitor cash position and working capital across 475 active accounts (319 suppliers, 156 "
                   "clients); review Statements of Account and follow up on outstanding balances to support liquidity."))
    story.append(b("Support IFRS-compliant annual audit (Kreston Menon Chartered Accountants) with audit-ready "
                   "documentation, disciplined internal record-keeping, and timely issue resolution."))
    story.append(Paragraph("Systems, Data &amp; Continuous Improvement", SUB))
    story.append(b("Led full ERP migration from Tally to Odoo: data validation, inventory database cleansing, "
                   "master data review, and cross-team co-ordination from planning through go-live, an "
                   "ERP-based reporting environment directly transferable to SAP-driven plant reporting."))
    story.append(b("Rebuilt a finance function that had no filing or documentation system from scratch, a "
                   "continuous-improvement initiative that cut document retrieval from days to minutes and made "
                   "monthly reporting repeatable."))
    story.append(b("Co-ordinate with ERP partners on system support, data reconciliations, and ongoing "
                   "improvements to reporting accuracy and timeliness."))
    story.append(Spacer(1, 4))

    story.extend(job("Ernst &amp; Young (EY)", "Bangalore, India", "Tax Analyst", "Nov 2023 – May 2024"))
    story.append(b("Conducted financial analysis and review of client financial statements, workpapers, and "
                   "supporting records; identified discrepancies, investigated root causes, and co-ordinated "
                   "resolution with stakeholders."))
    story.append(b("Reconciled financial data across multiple sources, ensuring accuracy and consistency across "
                   "reporting outputs."))
    story.append(b("Analysed high volumes of financial data across multi-client engagements, applying structured, "
                   "controls-minded review to identify errors and inconsistencies."))
    story.append(b("Co-ordinated with EY U.S. teams across time zones within a global multinational, delivering "
                   "accurate reporting under strict deadlines."))

    story.extend(section("Projects"))
    for title, dates, desc in [
        ("FP&amp;A Financial Model (Excel)", "In progress — 2026",
         "Driver-based model covering budgeting, forecasting, cost and variance analysis, and "
         "scenario/sensitivity tabs, demonstrating the planning-and-analysis deliverables of an operational "
         "finance function. Built in Excel using UAE sector financial data."),
        ("Financial Data Analytics Platform", "2024 – Present",
         "End-to-end financial data pipeline: automated ingestion from multiple live data sources, processing, "
         "structured storage, and analytical reporting outputs. Built in Python, demonstrating a data-driven "
         "decision-making approach."),
    ]:
        story += proj_row(title, dates, desc)

    story += education_section()

    story.extend(section("Certifications &amp; Professional Development"))
    for c in [
        "CMA (US) — In Progress (cost management &amp; performance measurement focus)",
        "Bloomberg Market Concepts — Bloomberg LP",
        "Financial Reporting — University of Illinois",
        "Economics of Money and Banking — Columbia University",
    ]:
        story.append(cert_line(c))

    build_pdf(story, "/Users/ashnad/my_career/resumes/Muhammed_Ashnad_Eaton_FPnA_Analyst.pdf")
