"""Framework catalog: identifiers, aliases and control labels.

Framework data lives in ``policyforge/data/frameworks/*.toml``. Control labels are short descriptions
written for PolicyForge. They identify a control; they do not reproduce the text of any standard.
"""

from __future__ import annotations

import re
import tomllib
from collections.abc import Iterable, Iterator, Mapping
from dataclasses import dataclass, field
from functools import cache
from importlib import resources

from .errors import TemplateError, UnknownFrameworkError
from .models import ControlRef, FrameworkInfo

_NORMALISE = re.compile(r"[^a-z0-9]+")


def normalise_key(value: str) -> str:
    """Lower-case a name and drop punctuation and spaces: ``"ISO 27001"`` -> ``"iso27001"``."""
    return _NORMALISE.sub("", value.lower())


@dataclass(frozen=True, slots=True)
class Framework:
    """A supported compliance framework and its control catalog."""

    key: str
    name: str
    short_name: str
    edition: str
    reference_note: str
    aliases: tuple[str, ...]
    controls: Mapping[str, str]
    expected: Mapping[str, tuple[str, ...]] = field(default_factory=dict)
    notes: Mapping[str, str] = field(default_factory=dict)

    @property
    def info(self) -> FrameworkInfo:
        return FrameworkInfo(
            self.key, self.name, self.short_name, self.edition, self.reference_note
        )

    def control(self, control_id: str) -> ControlRef:
        try:
            return ControlRef(control_id, self.controls[control_id])
        except KeyError:
            raise TemplateError(f"{self.short_name}: unknown control id {control_id!r}") from None

    def expected_for(self, template_id: str) -> tuple[ControlRef, ...]:
        """Controls a policy of this type is expected to address under this framework."""
        return tuple(self.control(c) for c in self.expected.get(template_id, ()))


def _parse(raw: Mapping[str, object], source: str) -> Framework:
    try:
        controls = raw["controls"]
        if not isinstance(controls, dict):
            raise TypeError("controls must be a table")
        expected = raw.get("expected", {})
        notes = raw.get("notes", {})
        assert isinstance(expected, dict) and isinstance(notes, dict)
        return Framework(
            key=str(raw["key"]),
            name=str(raw["name"]),
            short_name=str(raw["short_name"]),
            edition=str(raw["edition"]),
            reference_note=" ".join(str(raw["reference_note"]).split()),
            aliases=tuple(str(a) for a in raw.get("aliases", [])),  # type: ignore[attr-defined]
            controls={str(k): str(v) for k, v in controls.items()},
            expected={str(k): tuple(str(c) for c in v) for k, v in expected.items()},
            notes={str(k): " ".join(str(v).split()) for k, v in notes.items()},
        )
    except (KeyError, TypeError, AssertionError) as exc:
        raise TemplateError(f"invalid framework file {source}: {exc}") from exc


@cache
def _builtin() -> tuple[Framework, ...]:
    root = resources.files("policyforge") / "data" / "frameworks"
    out = []
    for entry in sorted(root.iterdir(), key=lambda e: e.name):
        if entry.name.endswith(".toml"):
            out.append(_parse(tomllib.loads(entry.read_text(encoding="utf-8")), entry.name))
    return tuple(out)


class FrameworkRegistry:
    """Resolves framework names and aliases. Matching ignores case, spaces and punctuation."""

    def __init__(self, frameworks: Iterable[Framework] | None = None) -> None:
        self._by_key: dict[str, Framework] = {}
        self._aliases: dict[str, str] = {}
        for fw in frameworks if frameworks is not None else _builtin():
            self.register(fw)

    def register(self, framework: Framework) -> None:
        self._by_key[framework.key] = framework
        for name in (framework.key, framework.name, framework.short_name, *framework.aliases):
            self._aliases[normalise_key(name)] = framework.key

    def resolve(self, name: str) -> Framework:
        key = self._aliases.get(normalise_key(name))
        if key is None:
            choices = ", ".join(fw.short_name for fw in self)
            raise UnknownFrameworkError(f"unknown framework {name!r}; supported: {choices}")
        return self._by_key[key]

    def __iter__(self) -> Iterator[Framework]:
        return iter(self._by_key.values())

    def __len__(self) -> int:
        return len(self._by_key)

    def keys(self) -> list[str]:
        return list(self._by_key)
