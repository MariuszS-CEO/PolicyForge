"""Word renderer (``pip install "policyforge[docx]"``), built on python-docx."""

from __future__ import annotations

from datetime import datetime, time
from pathlib import Path

from ..errors import RendererUnavailableError
from ..models import Policy


def write_docx(policy: Policy, path: Path) -> None:
    try:
        import docx
        from docx.shared import Pt
    except ImportError as exc:  # pragma: no cover - exercised only without the extra
        raise RendererUnavailableError(
            'DOCX output needs: pip install "policyforge[docx]"'
        ) from exc

    p, org, fw = policy, policy.organization, policy.framework
    d = docx.Document()
    d.styles["Normal"].font.name = "Calibri"
    d.styles["Normal"].font.size = Pt(10.5)
    props = d.core_properties
    props.title = f"{p.title} ({org.name})"
    props.author = org.owner
    props.last_modified_by = org.owner
    props.subject = f"{fw.short_name} policy template"
    props.keywords = fw.short_name
    props.comments = "Policy template. Not legal advice."
    stamp = datetime.combine(p.effective_date, time())
    props.created = props.modified = stamp
    props.revision = 1

    def table(rows: list[list[str]]) -> None:
        t = d.add_table(rows=0, cols=len(rows[0]))
        t.style = "Table Grid"
        for i, row in enumerate(rows):
            cells = t.add_row().cells
            for cell, text in zip(cells, row, strict=True):
                cell.text = text
                if i == 0:
                    for run in cell.paragraphs[0].runs:
                        run.bold = True

    d.add_heading(p.title, 0)
    d.add_paragraph(f"{org.name} · {fw.name} · Policy version {p.policy_version}")
    d.add_paragraph().add_run(f"Template notice. {p.notice}").italic = True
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
        ]
    )
    d.add_paragraph(p.summary)
    d.add_heading("1. Purpose", 1)
    d.add_paragraph(p.purpose)
    d.add_heading("2. Scope", 1)
    d.add_paragraph(p.scope)
    d.add_heading("3. Roles and responsibilities", 1)
    table([["Role", "Responsibilities"], *([r.role, r.responsibilities] for r in p.roles)])
    d.add_heading("4. Policy requirements", 1)
    for i, s in enumerate(p.sections, start=1):
        d.add_heading(f"4.{i} {s.title}", 2)
        for r in s.requirements:
            para = d.add_paragraph(style="List Bullet")
            para.add_run(f"{r.id} ").bold = True
            para.add_run(r.text)
            refs = ", ".join(c.control_id for c in r.controls)
            if refs:
                para.add_run(f" ({fw.short_name}: {refs})").italic = True
    d.add_heading(f"5. Framework alignment: {fw.short_name}", 1)
    if p.framework_note:
        d.add_paragraph(p.framework_note)
    table(
        [
            ["Control", "Description", "Addressed by"],
            *(
                [m.control.control_id, m.control.label, ", ".join(m.requirement_ids)]
                for m in p.control_mappings
            ),
        ]
    )
    d.add_paragraph(fw.reference_note).runs[0].italic = True
    d.add_heading("6. Exceptions", 1)
    d.add_paragraph(p.exceptions)
    d.add_heading("7. Enforcement", 1)
    d.add_paragraph(p.enforcement)
    d.add_heading("8. Review and maintenance", 1)
    d.add_paragraph(
        f"Reviewed at least every {p.review_cadence_months} months (next: {p.next_review.isoformat()}) and when:"
    )
    for t in p.review_triggers:
        d.add_paragraph(t, style="List Bullet")
    d.save(str(path))
    _set_application(path)


def _set_application(path: Path) -> None:
    import zipfile
    from io import BytesIO

    buf = BytesIO(path.read_bytes())
    out = BytesIO()
    with zipfile.ZipFile(buf, "r") as zin, zipfile.ZipFile(out, "w") as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "docProps/app.xml":
                data = data.replace(b">Microsoft Macintosh Word<", b">PolicyForge<")
                data = data.replace(b">Microsoft Office Word<", b">PolicyForge<")
            zout.writestr(item, data)
    path.write_bytes(out.getvalue())
