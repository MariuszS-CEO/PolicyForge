"""PDF renderer (``pip install "policyforge[pdf]"``), built on ReportLab."""

from __future__ import annotations

from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape

from ..errors import RendererUnavailableError
from ..models import Policy


def write_pdf(policy: Policy, path: Path) -> None:
    try:
        from reportlab.lib import colors
        from reportlab.lib.enums import TA_LEFT
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
        from reportlab.lib.units import mm
        from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle
    except ImportError as exc:  # pragma: no cover - exercised only without the extra
        raise RendererUnavailableError('PDF output needs: pip install "policyforge[pdf]"') from exc

    p, org, fw = policy, policy.organization, policy.framework
    ss = getSampleStyleSheet()
    brand = colors.HexColor("#1d4ed8")
    body = ParagraphStyle(
        "body", parent=ss["BodyText"], fontSize=9.5, leading=13.5, alignment=TA_LEFT
    )
    small = ParagraphStyle(
        "small", parent=body, fontSize=8, leading=10.5, textColor=colors.HexColor("#475569")
    )
    h1 = ParagraphStyle(
        "h1", parent=ss["Title"], fontSize=20, leading=24, alignment=TA_LEFT, spaceAfter=4
    )
    h2 = ParagraphStyle("h2", parent=ss["Heading2"], fontSize=12.5, textColor=brand, spaceBefore=10)
    h3 = ParagraphStyle("h3", parent=ss["Heading3"], fontSize=10.5, spaceBefore=6, spaceAfter=2)
    note = ParagraphStyle(
        "note",
        parent=small,
        backColor=colors.HexColor("#fff7ed"),
        borderPadding=6,
        textColor=colors.HexColor("#7c2d12"),
        spaceAfter=8,
    )

    def para(text: str, style: ParagraphStyle = body) -> Any:
        return Paragraph(escape(text), style)

    def table(rows: list[list[str]], widths: list[float]) -> Any:
        data = [
            [
                para(
                    c, small if i else ParagraphStyle("th", parent=small, fontName="Helvetica-Bold")
                )
                for c in row
            ]
            for i, row in enumerate(rows)
        ]
        t = Table(data, colWidths=widths, repeatRows=1)
        t.setStyle(
            TableStyle(
                [
                    ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#cbd5e1")),
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#f1f5f9")),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ]
            )
        )
        return t

    width = A4[0] - 36 * mm
    story: list[Any] = [
        para(p.title, h1),
        para(f"{org.name} · {fw.name} · Policy version {p.policy_version}", small),
        Spacer(1, 6),
        para(f"Template notice. {p.notice}", note),
        table(
            [
                ["Document ID", "Owner", "Approved by", "Effective", "Next review"],
                [
                    p.document_id,
                    org.owner,
                    org.approver,
                    p.effective_date.isoformat(),
                    p.next_review.isoformat(),
                ],
            ],
            [width * f for f in (0.18, 0.24, 0.24, 0.17, 0.17)],
        ),
        Spacer(1, 6),
        para(p.summary),
        para("1. Purpose", h2),
        para(p.purpose),
        para("2. Scope", h2),
        para(p.scope),
        para("3. Roles and responsibilities", h2),
        table(
            [["Role", "Responsibilities"], *([r.role, r.responsibilities] for r in p.roles)],
            [width * 0.28, width * 0.72],
        ),
        para("4. Policy requirements", h2),
    ]
    for i, s in enumerate(p.sections, start=1):
        story.append(para(f"4.{i} {s.title}", h3))
        for r in s.requirements:
            refs = ", ".join(c.control_id for c in r.controls)
            text = f"<b>{escape(r.id)}</b> {escape(r.text)}"
            if refs:
                text += f' <font color="#475569" size="8">({escape(fw.short_name)}: {escape(refs)})</font>'
            story.append(Paragraph(text, body))
            story.append(Spacer(1, 3))
    story += [para(f"5. Framework alignment: {fw.short_name}", h2)]
    if p.framework_note:
        story.append(para(p.framework_note))
    story += [
        Spacer(1, 4),
        table(
            [
                ["Control", "Description", "Addressed by"],
                *(
                    [m.control.control_id, m.control.label, ", ".join(m.requirement_ids)]
                    for m in p.control_mappings
                ),
            ],
            [width * 0.16, width * 0.56, width * 0.28],
        ),
        para(fw.reference_note, small),
        para("6. Exceptions", h2),
        para(p.exceptions),
        para("7. Enforcement", h2),
        para(p.enforcement),
        para("8. Review and maintenance", h2),
        para(
            f"Reviewed at least every {p.review_cadence_months} months "
            f"(next: {p.next_review.isoformat()}) and when:"
        ),
        *(para(f"• {t}") for t in p.review_triggers),
    ]

    def footer(canvas: Any, doc: Any) -> None:
        canvas.saveState()
        canvas.setFont("Helvetica", 7.5)
        canvas.setFillColor(colors.HexColor("#64748b"))
        canvas.drawString(
            18 * mm,
            10 * mm,
            f"{p.document_id} · {org.classification} · Policy template, not legal advice",
        )
        canvas.drawRightString(A4[0] - 18 * mm, 10 * mm, f"Page {doc.page}")
        canvas.restoreState()

    doc = SimpleDocTemplate(
        str(path),
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=16 * mm,
        bottomMargin=18 * mm,
        title=f"{p.title} ({org.name})",
        author=org.owner,
        subject=f"{fw.short_name} policy template",
        creator="PolicyForge",
        keywords=fw.short_name,
    )
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    data = path.read_bytes()
    data = data.replace(
        b"% ReportLab generated PDF document -- digest (opensource)\n", b"% PolicyForge\n"
    )
    data = data.replace(b" ReportLab Generated PDF document (opensource)", b" PolicyForge")
    data = data.replace(b"ReportLab PDF Library - \\(opensource\\)", b"PolicyForge")
    path.write_bytes(data)
