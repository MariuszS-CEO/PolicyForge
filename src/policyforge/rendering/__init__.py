"""Output renderers. Markdown, HTML and JSON need no extras; PDF and DOCX use optional extras."""

from __future__ import annotations

from pathlib import Path

from ..errors import ParameterError
from ..models import OUTPUT_FORMATS, OutputFormat, Policy, PolicyPack

_SUFFIX: dict[str, OutputFormat] = {
    ".md": "md",
    ".markdown": "md",
    ".html": "html",
    ".htm": "html",
    ".json": "json",
    ".pdf": "pdf",
    ".docx": "docx",
}


def infer_format(path: Path, fmt: str | None) -> OutputFormat:
    if fmt is not None:
        if fmt not in OUTPUT_FORMATS:
            raise ParameterError(
                f"unsupported format {fmt!r}; choose from {', '.join(OUTPUT_FORMATS)}"
            )
        return fmt
    try:
        return _SUFFIX[path.suffix.lower()]
    except KeyError:
        raise ParameterError(f"cannot infer output format from {path.name!r}; pass fmt=") from None


def write_policy(policy: Policy, path: Path, fmt: str | None = None) -> Path:
    kind = infer_format(path, fmt)
    path.parent.mkdir(parents=True, exist_ok=True)
    if kind == "md":
        path.write_text(policy.to_markdown(), encoding="utf-8")
    elif kind == "html":
        path.write_text(policy.to_html(), encoding="utf-8")
    elif kind == "json":
        path.write_text(policy.to_json() + "\n", encoding="utf-8")
    elif kind == "pdf":
        from .pdf import write_pdf

        write_pdf(policy, path)
    else:
        from .docx import write_docx

        write_docx(policy, path)
    return path


def write_pack(pack: PolicyPack, directory: Path, formats: tuple[OutputFormat, ...]) -> list[Path]:
    from .html import render_pack_html
    from .markdown import render_pack_markdown

    directory.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    for fmt in formats:
        for policy in pack.policies:
            written.append(write_policy(policy, directory / f"{policy.slug}.{fmt}", fmt))
    if "md" in formats:
        index = directory / "index.md"
        index.write_text(render_pack_markdown(pack), encoding="utf-8")
        written.append(index)
    if "html" in formats:
        index = directory / "index.html"
        index.write_text(render_pack_html(pack), encoding="utf-8")
        written.append(index)
    return written
