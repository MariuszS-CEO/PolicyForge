from __future__ import annotations

from pathlib import Path

import pytest

from policyforge.cli import main

from .conftest import REPO


def test_generate_to_stdout(capsys: pytest.CaptureFixture[str]) -> None:
    assert (
        main(
            [
                "generate",
                "-f",
                "ISO27001",
                "-t",
                "Access Control",
                "--org",
                "Brightpath Cloud (sample)",
            ]
        )
        == 0
    )
    out = capsys.readouterr().out
    assert out.startswith("# Access Control Policy")
    assert "Brightpath Cloud (sample)" in out


def test_generate_to_file_with_params(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    target = tmp_path / "ir.html"
    rc = main(
        [
            "generate",
            "-f",
            "soc2",
            "-t",
            "incident response",
            "-o",
            str(target),
            "--param",
            "sev1_response_minutes=10",
            "--effective-date",
            "2026-12-01",
        ]
    )
    assert rc == 0
    assert "within 10 minutes" in target.read_text("utf-8")
    assert "wrote" in capsys.readouterr().out


def test_pack_with_profile(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    profile = REPO / "examples" / "brightpath-profile.toml"
    rc = main(
        [
            "pack",
            "-f",
            "GDPR",
            "--profile",
            str(profile),
            "-o",
            str(tmp_path),
            "--formats",
            "md,json",
        ]
    )
    assert rc == 0
    assert "coverage 100%" in capsys.readouterr().out
    text = (tmp_path / "access-control.md").read_text("utf-8")
    assert "BPC-POL-AC" in text and "within 4 hours" in text
    assert (tmp_path / "vendor-management.json").exists()


def test_list_and_validate(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["list"]) == 0
    out = capsys.readouterr().out
    assert "ISO 27001" in out and "Business Continuity" in out
    assert main(["validate", "--strict"]) == 0
    assert capsys.readouterr().out.count(" ok") == 30


def test_errors_exit_2(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["generate", "-f", "PCI", "-t", "Access Control"]) == 2
    assert "unknown framework" in capsys.readouterr().err
    assert main(["generate", "-f", "ISO27001", "-t", "AC", "--param", "novalue"]) == 2
    assert main(["generate", "-f", "ISO27001", "-t", "AC", "--profile", "/nonexistent.toml"]) == 2


def test_bad_formats_argument() -> None:
    with pytest.raises(SystemExit):
        main(["pack", "-f", "ISO27001", "--formats", "rtf"])
