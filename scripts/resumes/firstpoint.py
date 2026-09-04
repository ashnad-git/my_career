from resume_utils import *

def build():
    """
    Tailored for: First Point Group (recruiter) — Financial Reporting Specialist
    (financial-services organisation, Dubai)
    URL: https://www.linkedin.com/jobs/view/4452232158
    Output: resumes/Muhammed_Ashnad_FirstPoint_FinancialReportingSpecialist.pdf
    Fit: STRETCH — banking regulatory (IFRS + CBUAE Prudential + Basel). Leads on genuine
    IFRS reporting / controls / audit overlap; CBUAE/Basel flagged as developing, not held.
    """
    story = []
    story += header(
        "Financial &amp; IFRS Reporting  |  Financial Statements, Controls &amp; Audit  |  "
        "M.Sc. Financial Economics  |  Ex-EY  |  Dubai"
    )

    story.extend(section("Professional Summary"))
    story.append(Paragraph(
        "Finance professional with M.Sc. Financial Economics and Big Four experience at Ernst &amp; Young, "
        "currently owning monthly, quarterly, and annual financial reporting and IFRS audit support at "
        "Promotech Advertising in Dubai. Strengths sit in IFRS financial reporting, financial statement "
        "preparation and review, management and performance reporting, financial controls, and working with "
        "external auditors. Applying for the Financial Reporting Specialist role within a financial-services "
        "organisation, bringing a strong IFRS reporting and financial-control foundation and keen to extend it "
        "into CBUAE and Basel regulatory reporting. Pursuing CMA (US).",
        BODY
    ))

    story.extend(section("Core Competencies"))
    for lbl, content in [
        ("Financial &amp; Regulatory Reporting",
         "IFRS Financial Reporting  ·  Financial Statement Preparation &amp; Review  ·  "
         "Management &amp; Performance Reporting  ·  Reporting Accuracy &amp; Compliance  ·  "
         "Regulatory Reporting (developing: CBUAE, Basel)"),
        ("Controls &amp; Governance",
         "Financial Control Framework  ·  Account Reconciliation  ·  External Audit Coordination  ·  "
         "Documentation &amp; Governance Standards"),
        ("Analytical &amp; Tools",
         "Financial Analysis  ·  Variance Analysis  ·  Advanced Excel (Power Query, Pivot Tables)  ·  "
         "Power BI  ·  ERP (Odoo, Tally)"),
    ]:
        story.append(Paragraph(lbl, SKLBL))
        story.append(Paragraph(content, SKBDY))

    story.extend(section("Professional Experience"))
    story.extend(job("Promotech Advertising", "Dubai, UAE", "Accounts and Operations Executive", "Feb 2025 – Present"))
    story.append(Paragraph("Financial Reporting &amp; Controls", SUB))
    story.append(b("Prepare monthly, quarterly, and annual financial reports and management summaries for "
                   "leadership, ensuring accuracy, timeliness, and compliance."))
    story.append(b("Support the IFRS-compliant annual audit (Kreston Menon Chartered Accountants): prepare "
                   "financial statements and supporting schedules, work directly with external auditors, and "
                   "resolve issues to close."))
    story.append(b("Strengthen the finance control framework: rebuilt filing, record-keeping, and audit-trail "
                   "processes from scratch, improving governance standards and reporting accuracy."))
    story.append(b("Produce management and performance reporting covering revenue, gross margin, and cost "
                   "variances, with written commentary for senior review."))
    story.append(b("Run month-end close: account reconciliations, ledger reviews, pre/post-closing checks, and "
                   "discrepancy clearance across all accounts before close date each month."))
    story.append(Paragraph("Systems &amp; Data", SUB))
    story.append(b("Led full ERP migration from Tally to Odoo and rebuilt reporting templates from scratch, "
                   "improving the accuracy and turnaround of periodic reporting."))
    story.append(Spacer(1, 4))

    story.extend(job("Ernst &amp; Young (EY)", "Bangalore, India", "Tax Analyst", "Nov 2023 – May 2024"))
    story.append(b("Reviewed client financial statements, workpapers, and supporting records within a global "
                   "professional-services and financial-services environment; identified discrepancies and "
                   "co-ordinated resolution."))
    story.append(b("Prepared and reviewed client financial filings and submissions, maintaining audit-ready "
                   "documentation and compliance under strict deadlines."))
    story.append(b("Reconciled financial data across multiple sources, ensuring accuracy and consistency across "
                   "reporting outputs."))
    story.append(b("Co-ordinated with EY U.S. teams and external stakeholders across time zones to deliver "
                   "reporting on time."))

    story.extend(section("Projects"))
    for title, dates, desc in [
        ("FP&amp;A Financial Model (Excel)", "In progress — 2026",
         "Driver-based model covering reporting, budgeting, forecasting, and variance analysis with scenario "
         "tabs, built in Excel using UAE sector financial data."),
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

    build_pdf(story, "/Users/ashnad/my_career/resumes/Muhammed_Ashnad_FirstPoint_FinancialReportingSpecialist.pdf")
