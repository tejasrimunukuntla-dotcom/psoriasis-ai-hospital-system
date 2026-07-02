"""
=========================================================
Psoriasis AI Analytics V2
PDF Report Generator
=========================================================
"""

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from datetime import datetime
import os


def generate_pdf_report(user, df, filename="report.pdf"):

    file_path = os.path.join("reports", filename)

    c = canvas.Canvas(file_path, pagesize=letter)

    c.setFont("Helvetica-Bold", 16)
    c.drawString(200, 750, "Psoriasis AI Medical Report")

    c.setFont("Helvetica", 12)

    c.drawString(50, 700, f"Name: {user['full_name']}")
    c.drawString(50, 680, f"User ID: {user['id']}")
    c.drawString(50, 660, f"Generated: {datetime.now()}")

    c.drawString(50, 620, f"Total Records: {len(df)}")

    if "prediction" in df.columns:
        summary = df["prediction"].value_counts()

        y = 580
        c.drawString(50, y, "Risk Summary:")

        for k, v in summary.items():
            y -= 20
            c.drawString(70, y, f"{k}: {v}")

    c.save()

    return file_path