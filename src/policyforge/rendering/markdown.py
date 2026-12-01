"""Markdown renderer. Output is GitHub-flavoured Markdown and diff-friendly for policy-as-code."""

from __future__ import annotations

from ..models import Policy, PolicyPack


def _cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ")


def render_markdown(policy: Policy) -> str:
    p, org, fw = policy, policy.organization, policy.framework
    out: list[str] = [
        f"# {p.title}",
        "",
        f"**{org.name}** · {fw.name} · Policy version {p.policy_version}",
        "",
        f"> **Template notice.** {p.notice}",
        "",
        "## Document control",
        "",
        "| Field | Value |",
        "|---|---|",
        f"| Document ID | {p.document_id} |",
        f"| Policy owner | {_cell(org.owner)} |",
        f"| Approved by | {_cell(org.approver)} |",
        f"| Classification | {_cell(org.classification)} |",
        f"| Effective date | {p.effective_date.isoformat()} |",
        f"| Next scheduled review | {p.next_review.isoformat()} |",
        f"| Framework | {fw.name} ({fw.edition}) |",
        f"| Template | `{p.template_id}` v{p.template_version} |",
        "",
        p.summary,
        "",
        "## 1. Purpose",
        "",
        p.purpose,
        "",
        "## 2. Scope",
        "",
        p.scope,
        "",
        "## 3. Roles and responsibilities",
        "",
        "| Role | Responsibilities |",
        "|---|---|",
        *(f"| {_cell(r.role)} | {_cell(r.responsibilities)} |" for r in p.roles),
        "",
        "## 4. Policy requirements",
        "",
        f"Requirements use **must** for mandatory statements. Control references point to {fw.short_name}.",
        "",
    ]
    for i, section in enumerate(p.sections, start=1):
        out += [f"### 4.{i} {section.title}", ""]
        for req in section.requirements:
            refs = ", ".join(c.control_id for c in req.controls)
            tail = f" *({fw.short_name}: {refs})*" if refs else ""
            out.append(f"- **{req.id}** {req.text}{tail}")
        out.append("")
    out += ["## 5. Framework alignment", ""]
    if p.framework_note:
        out += [p.framework_note, ""]
    out += [
        "| Control | Description | Addressed by |",
        "|---|---|---|",
        *(
            f"| {m.control.control_id} | {_cell(m.control.label)} | {', '.join(m.requirement_ids)} |"
            for m in p.control_mappings
        ),
        "",
        f"*{fw.reference_note}*",
        "",
    ]
    if p.uncovered_controls:
        out += [
            "**Expected controls not addressed by this template:** "
            + ", ".join(c.control_id for c in p.uncovered_controls),
            "",
        ]
    out += [
        "## 6. Exceptions",
        "",
        p.exceptions,
        "",
        "## 7. Enforcement",
        "",
        p.enforcement,
        "",
        "## 8. Review and maintenance",
        "",
        f"The policy owner reviews this policy at least every {p.review_cadence_months} months "
        f"(next review: {p.next_review.isoformat()}) and also when any of the following occurs:",
        "",
        *(f"- {t}" for t in p.review_triggers),
        "",
    ]
    if p.definitions:
        out += ["## 9. Definitions", "", "| Term | Definition |", "|---|---|"]
        out += [f"| {_cell(d.term)} | {_cell(d.definition)} |" for d in p.definitions]
        out.append("")
    if p.related_documents:
        out += ["## 10. Related documents", "", *(f"- {d}" for d in p.related_documents), ""]
    out += [
        "## Approval and revision history",
        "",
        "| Version | Date | Author | Approved by | Summary of changes |",
        "|---|---|---|---|---|",
        f"| {p.policy_version} | {p.effective_date.isoformat()} | {_cell(org.owner)} | "
        f"{_cell(org.approver)} | Initial issue from template `{p.template_id}` v{p.template_version} |",
        "",
    ]
    return "\n".join(out)


def render_pack_markdown(pack: PolicyPack) -> str:
    fw = pack.framework
    out = [
        f"# {pack.organization.name}: {fw.short_name} policy set",
        "",
        f"> Policy templates for review. Not legal advice and not evidence of {fw.short_name} compliance.",
        "",
        "| Policy | Document ID | Template | Requirements | Controls mapped |",
        "|---|---|---|---|---|",
    ]
    for p in pack.policies:
        out.append(
            f"| [{p.title}]({p.slug}.md) | {p.document_id} | `{p.template_id}` v{p.template_version} "
            f"| {len(p.requirements)} | {len(p.control_mappings)} |"
        )
    covered = sum(1 for r in pack.coverage if r.covered)
    out += [
        "",
        "## Control coverage",
        "",
        f"{covered} of {len(pack.coverage)} controls that PolicyForge expects this policy set to "
        f"address are mapped ({pack.coverage_ratio:.0%}). Coverage means a policy statement exists; "
        "it says nothing about whether the control operates effectively.",
        "",
        "| Control | Description | Policies |",
        "|---|---|---|",
    ]
    for row in pack.coverage:
        names = ", ".join(n.removesuffix(" Policy") for n in row.policies) or "**not mapped**"
        out.append(f"| {row.control.control_id} | {_cell(row.control.label)} | {names} |")
    out += ["", f"*{fw.reference_note}*", ""]
    return "\n".join(out)
