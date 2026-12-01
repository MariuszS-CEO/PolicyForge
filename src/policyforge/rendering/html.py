"""Self-contained HTML renderer (no external assets) for previews, intranets and printing."""

from __future__ import annotations

from html import escape

from ..models import Policy, PolicyPack

_CSS = """
:root{--ink:#0f172a;--muted:#475569;--line:#e2e8f0;--brand:#1d4ed8;--soft:#eff6ff;--warn:#fff7ed}
*{box-sizing:border-box}body{margin:0;font:15px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;
color:var(--ink);background:#f8fafc}.wrap{display:grid;grid-template-columns:260px 1fr;max-width:1240px;
margin:0 auto;gap:28px;padding:28px}nav{position:sticky;top:24px;align-self:start;background:#fff;
border:1px solid var(--line);border-radius:12px;padding:18px}nav h2{font-size:12px;letter-spacing:.08em;
text-transform:uppercase;color:var(--muted);margin:0 0 8px}nav a{display:block;color:var(--ink);
text-decoration:none;padding:3px 0;font-size:14px}nav a:hover{color:var(--brand)}main{background:#fff;
border:1px solid var(--line);border-radius:12px;padding:36px 44px}h1{margin:0 0 4px;font-size:30px}
h2{margin:34px 0 10px;font-size:20px;border-bottom:1px solid var(--line);padding-bottom:6px}
h3{font-size:16px;margin:22px 0 8px}.meta{color:var(--muted);margin-bottom:18px}.badge{display:inline-block;
background:var(--soft);color:var(--brand);border-radius:999px;padding:2px 10px;font-size:12px;font-weight:600;
margin-right:6px}.notice{background:var(--warn);border-left:4px solid #f97316;padding:12px 16px;border-radius:6px;
font-size:14px}table{border-collapse:collapse;width:100%;margin:10px 0;font-size:14px}th,td{border:1px solid
var(--line);padding:7px 10px;text-align:left;vertical-align:top}th{background:#f1f5f9}ul.req{list-style:none;
padding:0}ul.req li{padding:9px 0;border-bottom:1px dashed var(--line)}.rid{font-weight:700;color:var(--brand);
margin-right:6px}.ctl{display:inline-block;font:12px ui-monospace,SFMono-Regular,Menlo,monospace;background:#f1f5f9;
border:1px solid var(--line);border-radius:4px;padding:0 6px;margin:2px 4px 0 0}.ok{color:#15803d;font-weight:700;
text-align:center}.gap{color:#b91c1c;font-weight:700}.small{font-size:13px;color:var(--muted)}
.kpis{display:flex;gap:14px;margin:14px 0}.kpi{flex:1;border:1px solid var(--line);border-radius:10px;padding:12px}
.kpi b{display:block;font-size:24px}table.matrix td:nth-child(2){min-width:300px}table.matrix .ok{font-size:17px}@media print{nav{display:none}.wrap{display:block;padding:0}main{border:0}}
"""


def _e(text: str) -> str:
    return escape(text, quote=True)


def _page(title: str, nav: str, body: str) -> str:
    return (
        '<!doctype html>\n<html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        f"<title>{_e(title)}</title><style>{_CSS}</style></head><body>"
        f'<div class="wrap"><nav>{nav}</nav><main>{body}</main></div></body></html>\n'
    )


def render_html(policy: Policy) -> str:
    p, org, fw = policy, policy.organization, policy.framework
    toc = [
        ("purpose", "1. Purpose"),
        ("scope", "2. Scope"),
        ("roles", "3. Roles"),
        ("requirements", "4. Requirements"),
        ("alignment", f"5. {fw.short_name} alignment"),
        ("exceptions", "6. Exceptions"),
        ("enforcement", "7. Enforcement"),
        ("review", "8. Review"),
    ]
    nav = "<h2>Contents</h2>" + "".join(f'<a href="#{a}">{_e(t)}</a>' for a, t in toc)
    nav += f'<h2 style="margin-top:16px">Template</h2><div class="small">{_e(p.template_id)} v{_e(p.template_version)}<br>{_e(p.document_id)}</div>'
    b = [
        f"<h1>{_e(p.title)}</h1>",
        f'<div class="meta"><span class="badge">{_e(fw.short_name)}</span>'
        f'<span class="badge">v{_e(p.policy_version)}</span>{_e(org.name)} · effective '
        f"{p.effective_date.isoformat()} · next review {p.next_review.isoformat()}</div>",
        f'<div class="notice"><b>Template notice.</b> {_e(p.notice)}</div>',
        '<div class="kpis">'
        f'<div class="kpi"><b>{len(p.requirements)}</b>requirements</div>'
        f'<div class="kpi"><b>{len(p.control_mappings)}</b>{_e(fw.short_name)} controls mapped</div>'
        f'<div class="kpi"><b>{len(p.roles)}</b>roles</div>'
        f'<div class="kpi"><b>{p.review_cadence_months} mo</b>review cadence</div></div>',
        "<table><tr><th>Document ID</th><th>Owner</th><th>Approved by</th><th>Classification</th></tr>"
        f"<tr><td>{_e(p.document_id)}</td><td>{_e(org.owner)}</td><td>{_e(org.approver)}</td>"
        f"<td>{_e(org.classification)}</td></tr></table>",
        f"<p>{_e(p.summary)}</p>",
        f'<h2 id="purpose">1. Purpose</h2><p>{_e(p.purpose)}</p>',
        f'<h2 id="scope">2. Scope</h2><p>{_e(p.scope)}</p>',
        '<h2 id="roles">3. Roles and responsibilities</h2><table><tr><th>Role</th><th>Responsibilities</th></tr>',
        *(f"<tr><td>{_e(r.role)}</td><td>{_e(r.responsibilities)}</td></tr>" for r in p.roles),
        '</table><h2 id="requirements">4. Policy requirements</h2>',
    ]
    for i, s in enumerate(p.sections, start=1):
        b.append(f'<h3>4.{i} {_e(s.title)}</h3><ul class="req">')
        for r in s.requirements:
            chips = "".join(
                f'<span class="ctl" title="{_e(c.label)}">{_e(c.control_id)}</span>'
                for c in r.controls
            )
            b.append(f'<li><span class="rid">{_e(r.id)}</span>{_e(r.text)}<br>{chips}</li>')
        b.append("</ul>")
    b.append(f'<h2 id="alignment">5. Framework alignment: {_e(fw.name)}</h2>')
    if p.framework_note:
        b.append(f"<p>{_e(p.framework_note)}</p>")
    b.append("<table><tr><th>Control</th><th>Description</th><th>Addressed by</th></tr>")
    b += [
        f'<tr><td><span class="ctl">{_e(m.control.control_id)}</span></td><td>{_e(m.control.label)}</td>'
        f"<td>{_e(', '.join(m.requirement_ids))}</td></tr>"
        for m in p.control_mappings
    ]
    b.append(f'</table><p class="small">{_e(fw.reference_note)}</p>')
    b += [
        f'<h2 id="exceptions">6. Exceptions</h2><p>{_e(p.exceptions)}</p>',
        f'<h2 id="enforcement">7. Enforcement</h2><p>{_e(p.enforcement)}</p>',
        f'<h2 id="review">8. Review and maintenance</h2><p>Reviewed at least every '
        f"{p.review_cadence_months} months and when:</p><ul>",
        *(f"<li>{_e(t)}</li>" for t in p.review_triggers),
        "</ul>",
    ]
    return _page(f"{p.title} · {org.name}", nav, "".join(b))


def render_pack_html(pack: PolicyPack) -> str:
    fw = pack.framework
    short = [p.title.removesuffix(" Policy") for p in pack.policies]
    nav = "<h2>Policies</h2>" + "".join(
        f'<a href="{_e(p.slug)}.html">{_e(p.title)}</a>' for p in pack.policies
    )
    covered = sum(1 for r in pack.coverage if r.covered)
    b = [
        f"<h1>{_e(fw.short_name)} policy set</h1>",
        f'<div class="meta">{_e(pack.organization.name)} · {_e(fw.name)} ({_e(fw.edition)})</div>',
        '<div class="notice"><b>Templates for review.</b> Coverage shows that a policy statement maps '
        "to a control. It is not legal advice and not evidence that a control operates effectively.</div>",
        '<div class="kpis">'
        f'<div class="kpi"><b>{len(pack.policies)}</b>policies</div>'
        f'<div class="kpi"><b>{sum(len(p.requirements) for p in pack.policies)}</b>requirements</div>'
        f'<div class="kpi"><b>{covered}/{len(pack.coverage)}</b>expected controls mapped</div>'
        f'<div class="kpi"><b>{pack.coverage_ratio:.0%}</b>coverage</div></div>',
        '<h2>Control coverage matrix</h2><table class="matrix"><tr><th>Control</th><th>Description</th>',
        *(f"<th>{_e(s)}</th>" for s in short),
        "</tr>",
    ]
    for row in pack.coverage:
        cells = "".join(
            f'<td class="ok">{"&#10003;" if p.title in row.policies else ""}</td>'
            for p in pack.policies
        )
        flag = "" if row.covered else ' <span class="gap">gap</span>'
        b.append(
            f'<tr><td><span class="ctl">{_e(row.control.control_id)}</span>{flag}</td>'
            f"<td>{_e(row.control.label)}</td>{cells}</tr>"
        )
    b.append(f'</table><p class="small">{_e(fw.reference_note)}</p>')
    return _page(f"{fw.short_name} policy set · {pack.organization.name}", nav, "".join(b))
