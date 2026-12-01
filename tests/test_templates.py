"""Integrity checks on the shipped template and framework catalogs."""

from __future__ import annotations

from pathlib import Path

import pytest

from policyforge.errors import TemplateError
from policyforge.frameworks import FrameworkRegistry
from policyforge.templates import TemplateLibrary, builtin_templates, parse_template, render_text

from .conftest import FRAMEWORKS


def test_six_builtin_templates_with_versions() -> None:
    templates = builtin_templates()
    assert {t.id for t in templates} == {
        "access-control",
        "incident-response",
        "vendor-management",
        "remote-access",
        "business-continuity",
        "security-awareness",
    }
    assert all(t.version == "2026.1" for t in templates)
    assert len({t.code for t in templates}) == 6


def test_all_referenced_controls_exist_in_catalog() -> None:
    reg = FrameworkRegistry()
    for tpl in builtin_templates():
        for sec in tpl.sections:
            for req in sec.requirements:
                assert set(req.controls) <= set(FRAMEWORKS), req.id
                for key, ids in req.controls.items():
                    for cid in ids:
                        reg.resolve(key).control(cid)  # raises TemplateError if unknown


def test_expected_controls_exist_and_reference_builtin_templates() -> None:
    ids = {t.id for t in builtin_templates()}
    for fw in FrameworkRegistry():
        assert set(fw.expected) == ids, fw.key
        assert set(fw.notes) == ids, fw.key
        for tid in ids:
            fw.expected_for(tid)


def test_requirement_ids_follow_template_code() -> None:
    for tpl in builtin_templates():
        for sec in tpl.sections:
            assert sec.id.startswith(tpl.code + "-")
            for req in sec.requirements:
                assert req.id.startswith(sec.id + "."), req.id


def test_render_text_rejects_unknown_placeholder() -> None:
    with pytest.raises(TemplateError, match="unknown placeholder"):
        render_text("Hello {{ orgnization }}", {"organization": "X"}, where="t")
    assert render_text("A\n  {{ a }}\n\nB", {"a": "1"}, where="t") == "A 1\n\nB"


def _minimal() -> dict[str, object]:
    return {
        "schema_version": 1,
        "id": "x",
        "code": "X",
        "title": "X Policy",
        "version": "1",
        "summary": "s",
        "purpose": "p",
        "scope": "s",
        "exceptions": "e",
        "enforcement": "e",
        "roles": [{"role": "r", "responsibilities": "r"}],
        "sections": [{"id": "X-1", "title": "t", "requirements": [{"id": "X-1.1", "text": "t"}]}],
    }


def test_parse_template_validation() -> None:
    assert parse_template(_minimal(), "m").policy_type == "X"
    bad = _minimal() | {"schema_version": 2}
    with pytest.raises(TemplateError, match="schema_version"):
        parse_template(bad, "m")
    with pytest.raises(TemplateError, match="unknown top-level"):
        parse_template(_minimal() | {"purpse": "typo"}, "m")
    dup = _minimal()
    dup["sections"] = [
        {
            "id": "X-1",
            "title": "t",
            "requirements": [{"id": "X-1.1", "text": "a"}, {"id": "X-1.1", "text": "b"}],
        }
    ]
    with pytest.raises(TemplateError, match="duplicate"):
        parse_template(dup, "m")
    nested = _minimal()
    nested["sections"] = [
        {
            "id": "X-1",
            "title": "t",
            "requirements": [{"id": "X-1.1", "text": "a", "exceptions": "x"}],
        }
    ]
    with pytest.raises(TemplateError, match="unknown keys"):
        parse_template(nested, "m")
    missing = _minimal()
    del missing["purpose"]
    with pytest.raises(TemplateError, match="invalid template"):
        parse_template(missing, "m")


def test_template_dir_errors(tmp_path: Path) -> None:
    with pytest.raises(TemplateError, match="not found"):
        TemplateLibrary([tmp_path / "missing"])
    (tmp_path / "broken.toml").write_text("schema_version = [", encoding="utf-8")
    with pytest.raises(TemplateError):
        TemplateLibrary([tmp_path])


def test_custom_template_can_override_builtin(tmp_path: Path) -> None:
    src = next(t for t in builtin_templates() if t.id == "access-control").source
    from importlib import resources

    text = (resources.files("policyforge") / "data" / "policies" / src).read_text(encoding="utf-8")
    (tmp_path / "ac.toml").write_text(
        text.replace('version = "2026.1"', 'version = "2027.0-local"'), "utf-8"
    )
    lib = TemplateLibrary([tmp_path])
    assert lib.resolve("Access Control").version == "2027.0-local"
    assert len(lib) == 6
