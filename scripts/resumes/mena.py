from resume_utils import *

def build():
    """
    Tailored for: MENA Careers — Financial Analyst (corporate finance & treasury,
    financial-services group, Dubai). JD body is treasury/ALM-heavy.
    URL: https://www.linkedin.com/jobs/view/4457736787
    Output: resumes/Muhammed_Ashnad_MENACareers_FinancialAnalyst.pdf
    Fit: STRETCH (domain), no hard gate. Leads on genuine overlap (modelling, cash flow,
    balance-sheet analysis, Excel/Power BI). SAP BPC/Anaplan/ALM/FX not held; stated honestly.
    """
    story = []
    story += header(
        "Financial Analysis &amp; Modelling  |  Cash Flow &amp; Balance Sheet Analysis  |  "
        "Management Reporting  |  M.Sc. Financial Economics  |  Ex-EY  |  Dubai"
    )

    story.extend(section("Professional Summary"))
    story.append(Paragraph(
        "Finance professional with M.Sc. Financial Economics and Big Four experience at Ernst &amp; Young, "
        "currently delivering financial reporting, cash and working-capital monitoring, and analytical "
        "modelling at Promotech Advertising in Dubai. Strengths sit in financial modelling, cash flow and "
        "balance-sheet analysis, variance analysis, and turning finance data into decision-ready insight in "
        "Excel and Power BI. Applying for the Financial Analyst role supporting corporate finance and treasury "
        "within a financial-services group, bringing analytical and modelling capability, disciplined "
        "reporting, and strong stakeholder co-ordination. Pursuing CMA (US).",
        BODY
    ))

    story.extend(section("Core Competencies"))
    for lbl, content in [
        ("Financial Analysis &amp; Modelling",
         "Financial Modelling  ·  Consolidated Projections  ·  Cash Flow Forecasting  ·  "
         "Balance Sheet &amp; Cash Flow Analysis  ·  Variance Analysis  ·  "
         "Scenario &amp; Sensitivity Analysis  ·  KPI Tracking"),
        ("Reporting &amp; Business Intelligence",
         "Management Reporting  ·  Executive Dashboards (Power BI)  ·  "
         "Advanced Excel (Power Query, Pivot Tables, Financial Models)  ·  Data Visualisation"),
        ("Finance Operations &amp; Governance",
         "Month-End Close  ·  Working Capital &amp; Liquidity Monitoring  ·  Account Reconciliation  ·  "
         "Compliance &amp; Audit Documentation  ·  Stakeholder Management"),
    ]:
        story.append(Paragraph(lbl, SKLBL))
        story.append(Paragraph(content, SKBDY))

    story.extend(section("Professional Experience"))
    story.extend(job("Promotech Advertising", "Dubai, UAE", "Accounts and Operations Executive", "Feb 2025 – Present"))
    story.append(Paragraph("Analysis, Reporting &amp; Cash", SUB))
    story.append(b("Prepare monthly management reports and performance packs for the CEO covering revenue, gross "
                   "margin, cost variances, and cash position, with written commentary explaining the drivers."))
    story.append(b("Monitor cash position, working capital, and liquidity across 475 active accounts (319 "
                   "suppliers, 156 clients); track short-term cash needs and schedule supplier payments against "
                   "available funds."))
    story.append(b("Build and maintain Excel models and expenditure trackers; forecast costs, monitor actuals "
                   "against plan across cost categories, and flag material variances for management review."))
    story.append(b("Run month-end close: account reconciliations, ledger reviews, pre/post-closing checks, and "
                   "discrepancy clearance across all accounts before close date each month."))
    story.append(b("Support IFRS-compliant annual audit (Kreston Menon Chartered Accountants) with audit-ready "
                   "documentation and compliance record-keeping, co-ordinating with auditors and internal "
                   "stakeholders."))
    story.append(Paragraph("Systems &amp; Data", SUB))
    story.append(b("Led full ERP migration from Tally to Odoo: data validation, master data review, and "
                   "cross-team co-ordination from planning through go-live; rebuilt finance reporting templates "
                   "from scratch to improve accuracy and timeliness."))
    story.append(Spacer(1, 4))

    story.extend(job("Ernst &amp; Young (EY)", "Bangalore, India", "Tax Analyst", "Nov 2023 – May 2024"))
    story.append(b("Conducted financial analysis and review of client financial statements, workpapers, and "
                   "supporting records; identified discrepancies, investigated root causes, and co-ordinated "
                   "resolution with stakeholders."))
    story.append(b("Reconciled financial data across multiple sources, ensuring accuracy and consistency across "
                   "reporting outputs."))
    story.append(b("Analysed high volumes of financial data across multi-client engagements within a global "
                   "financial-services and professional-services environment, applying structured, "
                   "controls-minded review."))
    story.append(b("Co-ordinated with EY U.S. teams across time zones, delivering accurate reporting under "
                   "strict deadlines."))

    story.extend(section("Projects"))
    for title, dates, desc in [
        ("FP&amp;A Financial Model (Excel)", "In progress — 2026",
         "Driver-based model covering revenue and cost forecasting, cash flow, budgeting, variance analysis, "
         "and scenario/sensitivity tabs; demonstrates financial modelling and consolidated projection "
         "capability using UAE sector financial data."),
        ("Financial Data Analytics Platform", "2024 – Present",
         "End-to-end financial data pipeline: automated ingestion from multiple live data sources, processing, "
         "structured storage, and analytical reporting and dashboards. Built in Python."),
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

    build_pdf(story, "/Users/ashnad/my_career/resumes/Muhammed_Ashnad_MENACareers_FinancialAnalyst.pdf")
