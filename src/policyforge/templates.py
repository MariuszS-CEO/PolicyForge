"""Policy template loading and safe placeholder rendering.

Templates are TOML files (see ``docs/authoring-templates.md``). Text fields may contain
``{{ name }}`` placeholders. Only organization fields and declared template parameters may be used;
anything else is a :class:`~policyforge.errors.TemplateError`, so a typo never reaches a published
policy.
"""

from __future__ import annotations

import re
import tomllib
from collections.abc import Iterable, Iterator, Mapping
from dataclasses import dataclass
from functools import cache
from importlib import resources
from importlib.resources.abc import Traversable
from pathlib import Path
from typing import Any

from .errors import TemplateError, UnknownPolicyTypeError
from .frameworks import normalise_key

SCHEMA_VERSION = 1
PLACEHOLDER = re.compile(r"\{\{\s*([a-z_][a-z0-9_]*)\s*\}\}")


@dataclass(frozen=True, slots=True)
class Parameter:
    name: str
    default: str
    description: str


@dataclass(frozen=True, slots=True)
class RequirementTemplate:
    id: str
    text: str
    controls: Mapping[str, tuple[str, ...]]
    frameworks: tuple[str, ...] = ()

    def applies_to(self, framework_key: str) -> bool:
        return not self.frameworks or framework_key in self.frameworks


@dataclass(frozen=True, slots=True)
class SectionTemplate:
    id: str
    title: str
    requirements: tuple[RequirementTemplate, ...]


@dataclass(frozen=True, slots=True)
class PolicyTemplate:
    """A parsed, validated policy template. Rendering happens in :mod:`policyforge.builder`."""

    id: str
    title: str
    version: str
    code: str
    summary: str
    aliases: tuple[str, ...]
    parameters: Mapping[str, Parameter]
    purpose: str
    scope: str
    roles: tuple[tuple[str, str], ...]
    sections: tuple[SectionTemplate, ...]
    exceptions: str
    enforcement: str
    review_cadence_months: int
    review_triggers: tuple[str, ...]
    definitions: tuple[tuple[str, str], ...]
    related: tuple[str, ...]
    source: str

    @property
    def policy_type(self) -> str:
        """Human name without the trailing word "Policy", e.g. ``"Access Control"``."""
        return self.title.removesuffix(" Policy")


def render_text(text: str, context: Mapping[str, str], *, where: str) -> str:
    """Replace ``{{ name }}`` placeholders, failing loudly on unknown names."""

    def sub(match: re.Match[str]) -> str:
        name = match.group(1)
        if name not in context:
            raise TemplateError(f"{where}: unknown placeholder {{{{ {name} }}}}")
        return context[name]

    rendered = PLACEHOLDER.sub(sub, text).strip()
    paragraphs = re.split(r"\n\s*\n", rendered)
    return "\n\n".join(" ".join(p.split()) for p in paragraphs)


_TOP_KEYS = {
    "schema_version",
    "id",
    "code",
    "title",
    "version",
    "aliases",
    "summary",
    "parameters",
    "purpose",
    "scope",
    "roles",
    "sections",
    "exceptions",
    "enforcement",
    "review",
    "definitions",
    "related",
}
_REQ_KEYS = {"id", "text", "controls", "frameworks"}


def _req(raw: Mapping[str, Any], where: str) -> RequirementTemplate:
    unknown = set(raw) - _REQ_KEYS
    if unknown:
        raise TemplateError(
            f"{where}: requirement {raw.get('id')!r} has unknown keys {sorted(unknown)}"
        )
    controls = raw.get("controls", {})
    return RequirementTemplate(
        id=str(raw["id"]),
        text=str(raw["text"]).strip(),
        controls={str(k): tuple(str(c) for c in v) for k, v in controls.items()},
        frameworks=tuple(str(f) for f in raw.get("frameworks", [])),
    )


def parse_template(raw: Mapping[str, Any], source: str) -> PolicyTemplate:
    """Validate a decoded TOML document and return a :class:`PolicyTemplate`."""
    if raw.get("schema_version") != SCHEMA_VERSION:
        raise TemplateError(f"{source}: schema_version must be {SCHEMA_VERSION}")
    unknown = set(raw) - _TOP_KEYS
    if unknown:
        raise TemplateError(f"{source}: unknown top-level keys {sorted(unknown)}")
    try:
        params = {
            name: Parameter(name, str(spec["default"]), str(spec.get("description", "")))
            for name, spec in raw.get("parameters", {}).items()
        }
        sections = tuple(
            SectionTemplate(
                id=str(s["id"]),
                title=str(s["title"]),
                requirements=tuple(_req(r, source) for r in s["requirements"]),
            )
            for s in raw["sections"]
        )
        review = raw.get("review", {})
        tpl = PolicyTemplate(
            id=str(raw["id"]),
            title=str(raw["title"]),
            version=str(raw["version"]),
            code=str(raw["code"]),
            summary=str(raw["summary"]).strip(),
            aliases=tuple(str(a) for a in raw.get("aliases", [])),
            parameters=params,
            purpose=str(raw["purpose"]),
            scope=str(raw["scope"]),
            roles=tuple((str(r["role"]), str(r["responsibilities"])) for r in raw["roles"]),
            sections=sections,
            exceptions=str(raw["exceptions"]),
            enforcement=str(raw["enforcement"]),
            review_cadence_months=int(review.get("cadence_months", 12)),
            review_triggers=tuple(str(t) for t in review.get("triggers", [])),
            definitions=tuple(
                (str(d["term"]), str(d["definition"])) for d in raw.get("definitions", [])
            ),
            related=tuple(str(r) for r in raw.get("related", [])),
            source=source,
        )
    except (KeyError, TypeError, ValueError) as exc:
        raise TemplateError(f"{source}: invalid template ({exc})") from exc
    ids = [r.id for s in tpl.sections for r in s.requirements]
    if len(ids) != len(set(ids)):
        raise TemplateError(f"{source}: duplicate requirement ids")
    return tpl


def _load(entry: Traversable | Path) -> PolicyTemplate:
    try:
        raw = tomllib.loads(entry.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as exc:
        raise TemplateError(f"{entry.name}: {exc}") from exc
    return parse_template(raw, entry.name)


@cache
def builtin_templates() -> tuple[PolicyTemplate, ...]:
    root = resources.files("policyforge") / "data" / "policies"
    return tuple(
        _load(e) for e in sorted(root.iterdir(), key=lambda e: e.name) if e.name.endswith(".toml")
    )


class TemplateLibrary:
    """Built-in templates plus any user template directories (later directories win)."""

    def __init__(self, template_dirs: Iterable[str | Path] = ()) -> None:
        self._templates: dict[str, PolicyTemplate] = {}
        self._aliases: dict[str, str] = {}
        for tpl in builtin_templates():
            self.add(tpl)
        for directory in template_dirs:
            path = Path(directory)
            if not path.is_dir():
                raise TemplateError(f"template directory not found: {path}")
            for file in sorted(path.glob("*.toml")):
                self.add(_load(file))

    def add(self, template: PolicyTemplate) -> None:
        self._templates[template.id] = template
        for name in (
            template.id,
            template.title,
            template.policy_type,
            template.code,
            *template.aliases,
        ):
            self._aliases[normalise_key(name)] = template.id

    def resolve(self, policy_type: str) -> PolicyTemplate:
        key = normalise_key(policy_type)
        tid = self._aliases.get(key) or self._aliases.get(key.removesuffix("policy"))
        if tid is None:
            choices = ", ".join(t.policy_type for t in self)
            raise UnknownPolicyTypeError(
                f"unknown policy type {policy_type!r}; available: {choices}"
            )
        return self._templates[tid]

    def __iter__(self) -> Iterator[PolicyTemplate]:
        return iter(self._templates.values())

    def __len__(self) -> int:
        return len(self._templates)
