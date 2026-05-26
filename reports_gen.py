"""PDF report generation and email sending."""
import os
import smtplib
from email.message import EmailMessage
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak
)

from config import WEIGHTS, UNIVERSITY, DEPARTMENT


def _watermark(canvas_obj, doc):
    canvas_obj.saveState()
    canvas_obj.setFont("Helvetica-Bold", 40)
    canvas_obj.setFillColorRGB(0.9, 0.9, 0.9)
    canvas_obj.translate(300, 400)
    canvas_obj.rotate(45)
    canvas_obj.drawCentredString(0, 0, "CONFIDENTIAL")
    canvas_obj.restoreState()


def _make_radar_image(row, output_dir="reports/radar"):
    os.makedirs(output_dir, exist_ok=True)
    labels, values = [], []
    for s in WEIGHTS:
        if s in row and row[s] is not None and not pd.isna(row[s]):
            labels.append(s)
            values.append(row[s])

    if not labels:
        return None

    angles = np.linspace(0, 2 * np.pi, len(labels), endpoint=False).tolist()
    values_plot = values + values[:1]
    angles_plot = angles + angles[:1]

    fig, ax = plt.subplots(figsize=(4, 4), subplot_kw=dict(polar=True))
    ax.plot(angles_plot, values_plot, linewidth=2, color="#6366f1")
    ax.fill(angles_plot, values_plot, alpha=0.25, color="#6366f1")
    ax.set_thetagrids(np.degrees(angles), labels, fontsize=8)
    ax.set_ylim(0, 5)
    ax.set_title(f"{row['Course']}", pad=20, fontsize=10)

    safe_name = str(row["Course"]).replace("/", "_").replace("\\", "_").replace(" ", "_")
    filename = f"{output_dir}/{safe_name}_radar.png"
    plt.tight_layout()
    plt.savefig(filename, dpi=150)
    plt.close()
    return filename


def generate_course_pdf(row, output_dir="reports"):
    """Generate a PDF report for a single course."""
    os.makedirs(output_dir, exist_ok=True)
    course = row["Course"]
    safe_name = str(course).replace("/", "_").replace("\\", "_").replace(" ", "_")
    pdf_path = f"{output_dir}/{safe_name}_Report.pdf"

    doc = SimpleDocTemplate(pdf_path, pagesize=A4)
    styles = getSampleStyleSheet()
    story = []

    # Logo at the top
    logo_path = os.path.join(os.path.dirname(__file__), "images", "cs_logo.png")
    if os.path.exists(logo_path):
        logo = Image(logo_path, 1.2 * inch, 1.2 * inch)
        logo.hAlign = "CENTER"
        story.append(logo)
        story.append(Spacer(1, 10))

    # Header
    story.append(Paragraph(
        f"<b>{UNIVERSITY}</b><br/><b>{DEPARTMENT}</b><br/>"
        "<b>Course Feedback Evaluation Report</b>",
        styles["Title"]
    ))

    # Divider line
    hr_data = [["" * 80]]
    hr = Table(hr_data, colWidths=[5.5 * inch])
    hr.setStyle(TableStyle([
        ("LINEBELOW", (0, 0), (-1, 0), 1.5, colors.HexColor("#6366f1")),
    ]))
    story.append(hr)
    story.append(Spacer(1, 16))

    # Summary
    story.append(Paragraph(
        f"<b>Course:</b> {course}<br/>"
        f"<b>Responses:</b> {row.get('Responses', 'N/A')}<br/>"
        f"<b>Weighted Score:</b> {row['Weighted Score']}<br/>"
        f"<b>Grade:</b> {row['Grade']}<br/>"
        f"<b>RAG Status:</b> {row['RAG']}",
        styles["Normal"]
    ))
    story.append(Spacer(1, 20))

    # Radar chart
    radar_img = _make_radar_image(row)
    if radar_img and os.path.exists(radar_img):
        story.append(Paragraph("<b>Performance Profile</b>", styles["Heading2"]))
        story.append(Spacer(1, 10))
        story.append(Image(radar_img, 3.5 * inch, 3.5 * inch))
        story.append(Spacer(1, 20))

    # Score table
    table_data = [["Section", "Score (1-5)"]]
    for s in WEIGHTS:
        val = row.get(s)
        if val is not None and not pd.isna(val):
            table_data.append([s, round(val, 2)])

    table = Table(table_data, colWidths=[3 * inch, 2 * inch])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#6366f1")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("ALIGN", (1, 1), (-1, -1), "CENTER"),
        ("FONTSIZE", (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 8),
    ]))
    story.append(Paragraph("<b>Section-wise Scores</b>", styles["Heading2"]))
    story.append(Spacer(1, 10))
    story.append(table)
    story.append(Spacer(1, 30))

    # Certificate
    cert = ParagraphStyle("cert", fontSize=12, alignment=1, spaceAfter=10)
    story.append(Paragraph("COURSE PERFORMANCE CERTIFICATE", cert))
    story.append(Spacer(1, 10))
    story.append(Paragraph(
        f"This certifies that <b>{course}</b> achieved a <b>{row['Grade']}</b> "
        f"rating with a weighted score of <b>{row['Weighted Score']}</b>.",
        styles["Normal"]
    ))

    doc.build(story, onFirstPage=_watermark, onLaterPages=_watermark)
    return pdf_path


def send_email_report(recipient, course_name, pdf_path, smtp_server, smtp_port, sender_email, sender_password):
    """Send a PDF report via email."""
    msg = EmailMessage()
    msg["Subject"] = f"QEC Feedback Report – {course_name}"
    msg["From"] = sender_email
    msg["To"] = recipient
    msg.set_content(
        f"Dear Recipient,\n\nPlease find attached the QEC feedback report for: {course_name}.\n\n"
        f"Regards,\nQEC Feedback Intelligence System"
    )

    with open(pdf_path, "rb") as f:
        msg.add_attachment(
            f.read(), maintype="application", subtype="pdf",
            filename=f"{course_name}_Report.pdf"
        )

    with smtplib.SMTP(smtp_server, smtp_port) as server:
        server.starttls()
        server.login(sender_email, sender_password)
        server.send_message(msg)
