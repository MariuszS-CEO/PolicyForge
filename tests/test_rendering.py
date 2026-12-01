from __future__ import annotations

import zipfile
from pathlib import Path

import pytest

from policyforge import ParameterError, PolicyBuilder


def test_markdown_structure(builder: PolicyBuilder) -> None:
    md = builder.generate("ISO27001", "Access Control").to_markdown()
    assert md.startswith("# Access Control Policy\n")
    assert "| A.5.15 |" in md
    assert "Template notice" in md
    assert "ISO/IEC 27001:2022" in md


def test_html_is_self_contained_and_escaped(builder: PolicyBuilder) -> None:
    policy = builder.generate("GDPR", "Vendor Management", organization="Fish & <Chips> Ltd")
    html = policy.to_html()
    assert html.startswith("<!doctype html>")
    assert "Fish &amp; &lt;Chips&gt; Ltd" in html
    assert "<script" not in html and "http" not in html


@pytest.mark.parametrize("suffix", [".md", ".html", ".json", ".pdf", ".docx"])
def test_write_every_format(builder: PolicyBuilder, tmp_path: Path, suffix: str) -> None:
    out = builder.generate("SOC 2", "Business Continuity").write(tmp_path / f"bc{suffix}")
    data = out.read_bytes()
    assert len(data) > 1000
    if suffix == ".pdf":
        assert data.startswith(b"%PDF")
        assert b"PolicyForge" in data
    if suffix == ".docx":
        with zipfile.ZipFile(out) as z:
            core = z.read("docProps/core.xml").decode()
            body = z.read("word/document.xml").decode()
        assert "Brightpath Cloud (sample)" in core
        assert "python-docx" not in core
        assert "A1.3" in body


def test_explicit_format_and_errors(builder: PolicyBuilder, tmp_path: Path) -> None:
    policy = builder.generate("CIS", "Security Awareness")
    assert policy.write(tmp_path / "policy.txt", "md").read_text("utf-8").startswith("# Security")
    with pytest.raises(ParameterError):
        policy.write(tmp_path / "policy.txt")
    with pytest.raises(ParameterError):
        policy.write(tmp_path / "policy.md", "rtf")  # type: ignore[arg-type]


def test_pack_write(builder: PolicyBuilder, tmp_path: Path) -> None:
    pack = builder.generate_all("NIST CSF")
    files = pack.write(tmp_path, ("md", "html"))
    assert len(files) == 14
    index = (tmp_path / "index.md").read_text("utf-8")
    assert "(100%)" in index and "[Access Control Policy](access-control.md)" in index
    assert "Control coverage matrix" in (tmp_path / "index.html").read_text("utf-8")
