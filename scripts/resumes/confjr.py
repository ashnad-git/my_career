from resume_utils import *

def build():
    """
    Tailored for: Confidential Company — Financial Analyst, Junior (Dubai, 2-3 yrs)
    URL: https://www.naukrigulf.com/financial-analyst-junior-jobs-in-dubai-uae-in-confidential-2-to-3-years-n-jid-030726000985
    Output: resumes/Muhammed_Ashnad_ConfidentialCo_FinancialAnalystJunior.pdf
    Fit: STRONG — ungated core FP&A junior. Confidential employer (name role, not company).
    """
    story = []
    story += header(
        "Financial Analysis &amp; FP&amp;A  |  Financial Modelling, Budgeting &amp; Variance Analysis  |  "
        "M.Sc. Financial Economics  |  Ex-EY  |  Dubai"
    )

    story.extend(section("Professional Summary"))
    story.append(Paragraph(
        "Finance professional with M.Sc. Financial Economics and Big Four experience at Ernst &amp; Young, "
        "currently delivering financial reporting, month-end close, and management analysis at Promotech "
        "Advertising in Dubai. Hands-on with monthly, quarterly, and annual reporting, financial modelling for "
        "forecasting and budgeting, and analysing financial data to surface trends, variances, and KPIs. "
        "Applying for the Financial Analyst (Junior) role in a Dubai finance team, bringing accurate and timely "
        "reporting, disciplined variance analysis, and strong Excel modelling. Pursuing CMA (US).",
        BODY
    ))

    story.extend(section("Core Competencies"))
    for lbl, content in [
        ("Financial Analysis &amp; FP&amp;A",
         "Financial Reporting (Monthly / Quarterly / Annual)  ·  Financial Modelling  ·  "
         "Budgeting &amp; Forecasting  ·  Variance Analysis  ·  KPI Tracking  ·  "
         "Management Reporting  ·  Trend Analysis"),
        ("Reporting &amp; Tools",
         "Advanced Excel (Power Query, Pivot Tables, Financial Models)  ·  Power BI (Dashboards)  ·  "
         "Data Consolidation  ·  Microsoft PowerPoint"),
        ("Accounting Foundation",
         "Month-End Close  ·  Account Reconciliation  ·  AP/AR Management  ·  "
         "ERP (Odoo, Tally)  ·  Audit Support"),
    ]:
        story.append(Paragraph(lbl, SKLBL))
        story.append(Paragraph(content, SKBDY))

    story.extend(section("Professional Experience"))
    story.extend(job("Promotech Advertising", "Dubai, UAE", "Accounts and Operations Executive", "Feb 2025 – Present"))
    story.append(Paragraph("Reporting &amp; Analysis", SUB))
    story.append(b("Prepare monthly, quarterly, and annual financial reports and management summaries for the "
                   "CEO, ensuring accuracy and timeliness for management review."))
    story.append(b("Analyse financial data to identify trends, variances, and KPIs across revenue, gross margin, "
                   "and cost categories, providing actionable insights with written commentary."))
    story.append(b("Support the budgeting process: gather and consolidate inputs, maintain expenditure trackers, "
                   "and perform variance analysis against actuals."))
    story.append(b("Build and maintain Excel financial models supporting forecasting and cost planning."))
    story.append(b("Run month-end close: account reconciliations, ledger reviews, pre/post-closing checks, and "
                   "discrepancy clearance across all accounts before close date each month."))
    story.append(Paragraph("Systems &amp; Data", SUB))
    story.append(b("Led full ERP migration from Tally to Odoo and rebuilt finance reporting templates from "
                   "scratch, improving reporting accuracy and turnaround."))
    story.append(Spacer(1, 4))

    story.extend(job("Ernst &amp; Young (EY)", "Bangalore, India", "Tax Analyst", "Nov 2023 – May 2024"))
    story.append(b("Conducted financial analysis and review of client financial statements, workpapers, and "
                   "supporting records; identified discrepancies, investigated root causes, and co-ordinated "
                   "resolution with stakeholders."))
    story.append(b("Reconciled financial data across multiple sources, ensuring accuracy and consistency across "
                   "reporting outputs."))
    story.append(b("Analysed high volumes of financial data across multi-client engagements, applying "
                   "structured, disciplined review."))
    story.append(b("Co-ordinated with EY U.S. teams across time zones, delivering accurate reporting under "
                   "strict deadlines."))

    story.extend(section("Projects"))
    for title, dates, desc in [
        ("FP&amp;A Financial Model (Excel)", "In progress — 2026",
         "Driver-based model covering revenue and cost forecasting, budgeting, variance analysis, and KPI "
         "tracking with scenario/sensitivity tabs, built in Excel using UAE sector financial data."),
        ("Financial Data Analytics Platform (Python)", "2024 – Present",
         "End-to-end financial data pipeline: automated ingestion from multiple live data sources, processing, "
         "structured storage, and analytical reporting outputs."),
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

    build_pdf(story, "/Users/ashnad/my_career/resumes/Muhammed_Ashnad_ConfidentialCo_FinancialAnalystJunior.pdf")
