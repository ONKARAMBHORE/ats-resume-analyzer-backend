from io import BytesIO

from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch


def generate_pdf_report(analysis):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=30,
        leftMargin=30,
        topMargin=30,
        bottomMargin=30,
    )

    styles = getSampleStyleSheet()

    # Reduce paragraph spacing
    styles["Title"].spaceAfter = 5
    styles["Normal"].spaceAfter = 2
    styles["Heading2"].spaceBefore = 5
    styles["Heading2"].spaceAfter = 3

    elements = []

    elements.append(
        Paragraph(
            "ATS Resume Analysis Report",
            styles["Title"]
        )
    )

    elements.append(
        Paragraph(
            f"Resume: {analysis.resume.title}",
            styles["Normal"]
        )
    )

    elements.append(
        Paragraph(
            f"Job: {analysis.job.job_title}",
            styles["Normal"]
        )
    )

    elements.append(
        Paragraph(
            f"Company: {analysis.job.company_name}",
            styles["Normal"]
        )
    )

    score_data = [
        ["Metric", "Score"],
        ["Keyword Match", f"{analysis.keyword_match_percentage}%"],
        ["Skill Match", f"{analysis.skill_match_percentage}%"],
        ["Skills Score", f"{analysis.skills_score}%"],
        ["Experience Score", f"{analysis.experience_score}%"],
        ["Education Score", f"{analysis.education_score}%"],
        ["Overall ATS Score", f"{analysis.resume_score}%"],
        ["Category", analysis.score_category],
    ]

    table = Table(
        score_data,
        colWidths=[3.5 * inch, 2 * inch]
    )

    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.black),
            ("ALIGN", (1, 0), (1, -1), "CENTER"),

            # Reduced table padding
            ("TOPPADDING", (0, 0), (-1, -1), 3),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
            ("LEFTPADDING", (0, 0), (-1, -1), 5),
            ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ])
    )

    elements.append(table)

    elements.append(
        Paragraph(
            "Matched Skills",
            styles["Heading2"]
        )
    )

    matched_skills = ", ".join(analysis.matched_skills)

    elements.append(
        Paragraph(
            matched_skills or "None",
            styles["Normal"]
        )
    )

    elements.append(
        Paragraph(
            "Missing Skills",
            styles["Heading2"]
        )
    )

    missing_skills = ", ".join(analysis.missing_skills)

    elements.append(
        Paragraph(
            missing_skills or "None",
            styles["Normal"]
        )
    )

    elements.append(
        Paragraph(
            "Missing Keywords",
            styles["Heading2"]
        )
    )

    missing_keywords = ", ".join(
        analysis.missing_keywords[:50]
    )

    elements.append(
        Paragraph(
            missing_keywords or "None",
            styles["Normal"]
        )
    )

    document.build(elements)

    buffer.seek(0)

    return buffer