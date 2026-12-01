"""Typed result objects returned by :class:`policyforge.PolicyBuilder`.

These dataclasses are the stable public contract of :meth:`PolicyBuilder.generate`. They are frozen,
contain only plain data, and can be serialised with :meth:`Policy.to_dict`.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import asdict, dataclass, field
from datetime import date
from pathlib import Path
from typing import Any, Literal

OutputFormat = Literal["md", "html", "json", "pdf", "docx"]
OUTPUT_FORMATS: tuple[OutputFormat, ...] = ("md", "html", "json", "pdf", "docx")

TEMPLATE_NOTICE = (
    "This document is a policy template produced with PolicyForge. It is not legal advice, not a "
    "certification or attestation, and not a substitute for qualified counsel or an auditor. Review "
    "and adapt every statement to your organization, systems and obligations before approval."
)


@dataclass(frozen=True, slots=True)
class Organization:
    """Who the policy is written for. All fields are free text and appear in the output."""

    name: str = "Your Organization"
    owner: str = "Chief Information Security Officer"
    approver: str = "Executive Leadership Team"
    classification: str = "Internal"
    document_prefix: str | None = None

    @property
    def prefix(self) -> str:
        """Short document-ID prefix, derived from the organization name when not set."""
        if self.document_prefix:
            return self.document_prefix.upper()
        words = [
            w for w in self.name.replace("(", " ").replace(")", " ").split() if w[:1].isalpha()
        ]
        initials = "".join(w[0] for w in words[:3]).upper()
        return initials or "ORG"

    @classmethod
    def coerce(cls, value: str | Organization | Mapping[str, Any] | None) -> Organization:
        """Build an :class:`Organization` from a name, mapping, existing instance or ``None``."""
        if value is None:
            return cls()
        if isinstance(value, Organization):
            return value
        if isinstance(value, str):
            return cls(name=value)
        allowed = {"name", "owner", "approver", "classification", "document_prefix"}
        unknown = set(value) - allowed
        if unknown:
            raise TypeError(f"unknown organization field(s): {', '.join(sorted(unknown))}")
        return cls(**{k: str(v) for k, v in value.items()})


@dataclass(frozen=True, slots=True)
class ControlRef:
    """A single framework control identifier with a short PolicyForge-authored label."""

    control_id: str
    label: str


@dataclass(frozen=True, slots=True)
class Requirement:
    """One numbered, testable policy statement and the framework controls it supports."""

    id: str
    text: str
    controls: tuple[ControlRef, ...] = ()


@dataclass(frozen=True, slots=True)
class Section:
    """A group of related requirements, for example "Account lifecycle"."""

    id: str
    title: str
    requirements: tuple[Requirement, ...]


@dataclass(frozen=True, slots=True)
class Role:
    role: str
    responsibilities: str


@dataclass(frozen=True, slots=True)
class Definition:
    term: str
    definition: str


@dataclass(frozen=True, slots=True)
class ControlMapping:
    """A framework control and the requirement IDs in this policy that address it."""

    control: ControlRef
    requirement_ids: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class FrameworkInfo:
    key: str
    name: str
    short_name: str
    edition: str
    reference_note: str


@dataclass(frozen=True, slots=True)
class Policy:
    """A fully rendered policy document.

    ``Policy`` is format-neutral. Use :meth:`to_markdown`, :meth:`to_html`, :meth:`to_dict` or
    :meth:`write` to produce output.
    """

    document_id: str
    title: str
    policy_type: str
    framework: FrameworkInfo
    organization: Organization
    policy_version: str
    template_id: str
    template_version: str
    effective_date: date
    next_review: date
    review_cadence_months: int
    summary: str
    purpose: str
    scope: str
    roles: tuple[Role, ...]
    sections: tuple[Section, ...]
    framework_note: str
    control_mappings: tuple[ControlMapping, ...]
    uncovered_controls: tuple[ControlRef, ...]
    exceptions: str
    enforcement: str
    review_triggers: tuple[str, ...]
    definitions: tuple[Definition, ...]
    related_documents: tuple[str, ...]
    parameters: Mapping[str, str] = field(default_factory=dict)
    notice: str = TEMPLATE_NOTICE

    @property
    def requirements(self) -> tuple[Requirement, ...]:
        """All requirements across sections, in document order."""
        return tuple(r for s in self.sections for r in s.requirements)

    @property
    def control_ids(self) -> tuple[str, ...]:
        """Distinct framework control IDs referenced by this policy, in mapping order."""
        return tuple(m.control.control_id for m in self.control_mappings)

    @property
    def slug(self) -> str:
        return self.template_id

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-serialisable dictionary of the policy."""
        data = asdict(self)
        data["effective_date"] = self.effective_date.isoformat()
        data["next_review"] = self.next_review.isoformat()
        data["parameters"] = dict(self.parameters)
        return data

    def to_json(self, *, indent: int = 2) -> str:
        import json

        return json.dumps(self.to_dict(), indent=indent, ensure_ascii=False)

    def to_markdown(self) -> str:
        from .rendering.markdown import render_markdown

        return render_markdown(self)

    def to_html(self) -> str:
        from .rendering.html import render_html

        return render_html(self)

    def write(self, path: str | Path, fmt: OutputFormat | None = None) -> Path:
        """Write the policy to ``path``. The format is inferred from the suffix when not given."""
        from .rendering import write_policy

        return write_policy(self, Path(path), fmt)


@dataclass(frozen=True, slots=True)
class CoverageRow:
    control: ControlRef
    policies: tuple[str, ...]

    @property
    def covered(self) -> bool:
        return bool(self.policies)


@dataclass(frozen=True, slots=True)
class PolicyPack:
    """Every policy type rendered for one framework, plus a control coverage matrix."""

    framework: FrameworkInfo
    organization: Organization
    policies: tuple[Policy, ...]
    coverage: tuple[CoverageRow, ...]

    @property
    def coverage_ratio(self) -> float:
        if not self.coverage:
            return 1.0
        return sum(1 for r in self.coverage if r.covered) / len(self.coverage)

    def write(
        self, directory: str | Path, formats: tuple[OutputFormat, ...] = ("md",)
    ) -> list[Path]:
        """Write every policy and an ``index`` file in each requested format."""
        from .rendering import write_pack

        return write_pack(self, Path(directory), formats)
