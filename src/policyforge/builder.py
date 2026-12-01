"""The public entry point: :class:`PolicyBuilder`."""

from __future__ import annotations

import calendar
from collections.abc import Iterable, Mapping
from datetime import date
from pathlib import Path
from typing import Any

from .errors import ParameterError
from .frameworks import Framework, FrameworkRegistry
from .models import (
    ControlMapping,
    ControlRef,
    CoverageRow,
    Definition,
    Organization,
    Policy,
    PolicyPack,
    Requirement,
    Role,
    Section,
)
from .templates import PolicyTemplate, TemplateLibrary, render_text


def _add_months(start: date, months: int) -> date:
    month_index = start.month - 1 + months
    year, month = start.year + month_index // 12, month_index % 12 + 1
    return date(year, month, min(start.day, calendar.monthrange(year, month)[1]))


class PolicyBuilder:
    """Generate framework-mapped policy documents from versioned templates.

    >>> from policyforge import PolicyBuilder
    >>> builder = PolicyBuilder()
    >>> policy = builder.generate(framework="ISO27001", policy_type="Access Control")
    >>> policy.title
    'Access Control Policy'

    Args:
        organization: Default organization for every document: a name, a mapping of
            :class:`~policyforge.Organization` fields, or an ``Organization``.
        parameters: Default template parameter overrides applied to every policy type that
            declares them (unknown names are ignored here and rejected in :meth:`generate`).
        template_dirs: Extra directories of ``*.toml`` policy templates. A template whose ``id``
            matches a built-in replaces it.
        today: Fixed "today" used for effective dates, useful for reproducible builds.
    """

    def __init__(
        self,
        organization: str | Organization | Mapping[str, Any] | None = None,
        *,
        parameters: Mapping[str, object] | None = None,
        template_dirs: Iterable[str | Path] = (),
        today: date | None = None,
    ) -> None:
        self.organization = Organization.coerce(organization)
        self.default_parameters = {k: str(v) for k, v in (parameters or {}).items()}
        self.frameworks = FrameworkRegistry()
        self.templates = TemplateLibrary(template_dirs)
        self._today = today

    # ------------------------------------------------------------------ discovery
    def list_frameworks(self) -> list[str]:
        """Display names of supported frameworks."""
        return [fw.short_name for fw in self.frameworks]

    def list_policy_types(self) -> list[str]:
        """Policy types available to :meth:`generate` (built-in plus custom templates)."""
        return [t.policy_type for t in self.templates]

    # ------------------------------------------------------------------ generation
    def generate(
        self,
        framework: str,
        policy_type: str,
        *,
        organization: str | Organization | Mapping[str, Any] | None = None,
        owner: str | None = None,
        approver: str | None = None,
        effective_date: date | str | None = None,
        policy_version: str = "1.0",
        review_cadence_months: int | None = None,
        parameters: Mapping[str, object] | None = None,
    ) -> Policy:
        """Render one policy for one framework.

        Args:
            framework: ``"ISO27001"``, ``"ISO 27001"``, ``"SOC 2"``, ``"NIST CSF"``, ``"CIS"``,
                ``"GDPR"`` or any registered alias. Case, spaces and punctuation are ignored.
            policy_type: ``"Access Control"``, ``"Incident Response Policy"``, ``"vendor-management"``
                and similar names or aliases.
            organization: Overrides the builder's default organization.
            owner, approver: Override the organization's owner and approver for this document.
            effective_date: ``date`` or ISO ``YYYY-MM-DD`` string. Defaults to today.
            policy_version: Version of *your* policy document (independent of the template version).
            review_cadence_months: Overrides the template's review cadence.
            parameters: Values for parameters declared by the template, e.g.
                ``{"access_review_frequency": "monthly"}``.

        Raises:
            UnknownFrameworkError, UnknownPolicyTypeError, ParameterError, TemplateError
        """
        fw = self.frameworks.resolve(framework)
        tpl = self.templates.resolve(policy_type)
        org = Organization.coerce(organization) if organization is not None else self.organization
        if owner or approver:
            org = Organization(
                org.name,
                owner or org.owner,
                approver or org.approver,
                org.classification,
                org.document_prefix,
            )
        params = self._parameters(tpl, parameters)
        start = self._effective(effective_date)
        cadence = review_cadence_months or tpl.review_cadence_months
        if cadence < 1:
            raise ParameterError("review_cadence_months must be at least 1")
        return self._render(tpl, fw, org, params, start, cadence, policy_version)

    def generate_all(self, framework: str, **kwargs: Any) -> PolicyPack:
        """Render every available policy type for ``framework`` and compute control coverage."""
        fw = self.frameworks.resolve(framework)
        shared = dict(kwargs)
        overrides = shared.pop("parameters", None) or {}
        policies = []
        for tpl in self.templates:
            own = {k: v for k, v in overrides.items() if k in tpl.parameters}
            policies.append(self.generate(fw.key, tpl.id, parameters=own, **shared))
        expected: dict[str, ControlRef] = {}
        for tpl in self.templates:
            for ref in fw.expected_for(tpl.id):
                expected.setdefault(ref.control_id, ref)
        coverage = tuple(
            CoverageRow(ref, tuple(p.title for p in policies if cid in p.control_ids))
            for cid, ref in sorted(expected.items(), key=lambda kv: _sort_key(kv[0]))
        )
        org = policies[0].organization if policies else self.organization
        return PolicyPack(fw.info, org, tuple(policies), coverage)

    # ------------------------------------------------------------------ internals
    def _effective(self, value: date | str | None) -> date:
        if value is None:
            return self._today or date.today()
        if isinstance(value, date):
            return value
        try:
            return date.fromisoformat(value)
        except ValueError:
            raise ParameterError(f"effective_date must be YYYY-MM-DD, got {value!r}") from None

    def _parameters(
        self, tpl: PolicyTemplate, given: Mapping[str, object] | None
    ) -> dict[str, str]:
        values = {name: p.default for name, p in tpl.parameters.items()}
        values.update({k: v for k, v in self.default_parameters.items() if k in values})
        for key, value in (given or {}).items():
            if key not in values:
                known = ", ".join(sorted(values)) or "none"
                raise ParameterError(f"{tpl.title} has no parameter {key!r} (known: {known})")
            text = str(value).strip()
            if not text:
                raise ParameterError(f"parameter {key!r} must not be empty")
            values[key] = text
        return values

    def _render(
        self,
        tpl: PolicyTemplate,
        fw: Framework,
        org: Organization,
        params: dict[str, str],
        start: date,
        cadence: int,
        version: str,
    ) -> Policy:
        ctx = {
            "organization": org.name,
            "owner": org.owner,
            "approver": org.approver,
            "framework": fw.short_name,
            "review_cadence_months": str(cadence),
            **params,
        }

        def r(text: str, where: str) -> str:
            return render_text(text, ctx, where=f"{tpl.source}:{where}")

        sections: list[Section] = []
        mapping: dict[str, list[str]] = {}
        for sec in tpl.sections:
            reqs = []
            for req in sec.requirements:
                if not req.applies_to(fw.key):
                    continue
                refs = tuple(fw.control(cid) for cid in req.controls.get(fw.key, ()))
                for ref in refs:
                    mapping.setdefault(ref.control_id, []).append(req.id)
                reqs.append(Requirement(req.id, r(req.text, req.id), refs))
            if reqs:
                sections.append(Section(sec.id, sec.title, tuple(reqs)))

        mappings = tuple(
            ControlMapping(fw.control(cid), tuple(ids))
            for cid, ids in sorted(mapping.items(), key=lambda kv: _sort_key(kv[0]))
        )
        uncovered = tuple(ref for ref in fw.expected_for(tpl.id) if ref.control_id not in mapping)
        return Policy(
            document_id=f"{org.prefix}-POL-{tpl.code}",
            title=tpl.title,
            policy_type=tpl.policy_type,
            framework=fw.info,
            organization=org,
            policy_version=version,
            template_id=tpl.id,
            template_version=tpl.version,
            effective_date=start,
            next_review=_add_months(start, cadence),
            review_cadence_months=cadence,
            summary=r(tpl.summary, "summary"),
            purpose=r(tpl.purpose, "purpose"),
            scope=r(tpl.scope, "scope"),
            roles=tuple(Role(r(a, "roles"), r(b, "roles")) for a, b in tpl.roles),
            sections=tuple(sections),
            framework_note=r(fw.notes.get(tpl.id, ""), "framework note"),
            control_mappings=mappings,
            uncovered_controls=uncovered,
            exceptions=r(tpl.exceptions, "exceptions"),
            enforcement=r(tpl.enforcement, "enforcement"),
            review_triggers=tuple(r(t, "review") for t in tpl.review_triggers),
            definitions=tuple(Definition(a, r(b, "definitions")) for a, b in tpl.definitions),
            related_documents=tuple(tpl.related),
            parameters=dict(params),
        )


def _sort_key(control_id: str) -> tuple[object, ...]:
    """Natural sort so ``A.5.9`` precedes ``A.5.15`` and ``6.2`` precedes ``14.1``."""
    import re

    return tuple(int(p) if p.isdigit() else p for p in re.split(r"(\d+)", control_id))
