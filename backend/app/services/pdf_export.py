"""Render a PDF search report using reportlab."""
import io
from datetime import datetime
from reportlab.lib import colors
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle


def render_search_pdf(query: str, total: int, rows: list[dict]) -> bytes:
    buf = io.BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=LETTER, title="ADYE Dark Intel Export")
    styles = getSampleStyleSheet()
    story = [
        Paragraph("<b>ADYE Dark Intel - Threat Intelligence Report</b>", styles["Title"]),
        Spacer(1, 12),
        Paragraph(f"Query: <b>{query}</b>", styles["Normal"]),
        Paragraph(f"Total results: {total}", styles["Normal"]),
        Paragraph(f"Generated: {datetime.utcnow().isoformat()}Z", styles["Normal"]),
        Spacer(1, 16),
    ]
    data = [["Value", "Type", "Source", "Risk", "Tags"]]
    for r in rows[:200]:
        data.append([
            (r.get("value") or "")[:80],
            r.get("type", ""),
            r.get("source", ""),
            f"{r.get('risk_score', 0):.0f}",
            ",".join((r.get("tags") or [])[:5]),
        ])
    tbl = Table(data, colWidths=[200, 60, 80, 50, 120])
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0f172a")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
        ("GRID", (0, 0), (-1, -1), 0.3, colors.grey),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.whitesmoke, colors.HexColor("#f1f5f9")]),
    ]))
    story.append(tbl)
    doc.build(story)
    return buf.getvalue()
