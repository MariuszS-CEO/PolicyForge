"""Command-line interface: ``policyforge generate | pack | list | validate``."""

from __future__ import annotations

import argparse
import sys
import tomllib
from collections.abc import Sequence
from pathlib import Path
from typing import Any, cast

from . import __version__
from .builder import PolicyBuilder
from .errors import PolicyForgeError
from .models import OUTPUT_FORMATS, OutputFormat


def _profile(path: str | None) -> dict[str, Any]:
    """Load an organization profile TOML with optional ``[organization]`` and ``[parameters]``."""
    if not path:
        return {}
    try:
        return tomllib.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as exc:
        raise PolicyForgeError(f"cannot read profile {path}: {exc}") from exc


def _params(pairs: Sequence[str]) -> dict[str, str]:
    out: dict[str, str] = {}
    for pair in pairs:
        key, sep, value = pair.partition("=")
        if not sep or not key.strip():
            raise PolicyForgeError(f"--param expects NAME=VALUE, got {pair!r}")
        out[key.strip()] = value.strip()
    return out


def _builder(args: argparse.Namespace) -> tuple[PolicyBuilder, dict[str, Any]]:
    profile = _profile(getattr(args, "profile", None))
    org: dict[str, Any] = dict(profile.get("organization", {}))
    for field in ("name", "owner", "approver"):
        value = getattr(args, f"org_{field}" if field == "name" else field, None)
        if value:
            org[field] = value
    params = {**profile.get("parameters", {}), **_params(getattr(args, "param", []) or [])}
    builder = PolicyBuilder(org or None, template_dirs=getattr(args, "templates", None) or ())
    kwargs: dict[str, Any] = (
        {"policy_version": args.policy_version} if hasattr(args, "policy_version") else {}
    )
    if getattr(args, "effective_date", None):
        kwargs["effective_date"] = args.effective_date
    return builder, {"params": params, **kwargs}


def _formats(value: str) -> tuple[OutputFormat, ...]:
    items = tuple(v.strip() for v in value.split(",") if v.strip())
    bad = [v for v in items if v not in OUTPUT_FORMATS]
    if bad or not items:
        raise argparse.ArgumentTypeError(f"formats must be from {', '.join(OUTPUT_FORMATS)}")
    return cast(tuple[OutputFormat, ...], items)


def cmd_generate(args: argparse.Namespace) -> int:
    builder, opts = _builder(args)
    params = opts.pop("params")
    tpl = builder.templates.resolve(args.policy_type)
    own = {k: v for k, v in params.items() if k in tpl.parameters or k in _params(args.param or [])}
    policy = builder.generate(args.framework, args.policy_type, parameters=own, **opts)
    if args.output in (None, "-"):
        sys.stdout.write(
            policy.to_markdown()
            if args.format in (None, "md")
            else policy.to_html()
            if args.format == "html"
            else policy.to_json() + "\n"
        )
        return 0
    path = policy.write(args.output, args.format)
    print(
        f"wrote {path} ({len(policy.requirements)} requirements, "
        f"{len(policy.control_mappings)} controls mapped to {policy.framework.short_name})"
    )
    return 0


def cmd_pack(args: argparse.Namespace) -> int:
    builder, opts = _builder(args)
    pack = builder.generate_all(args.framework, parameters=opts.pop("params"), **opts)
    files = pack.write(args.output, args.formats)
    print(
        f"{pack.framework.short_name}: {len(pack.policies)} policies, {len(files)} files in {args.output}"
    )
    print(
        f"control coverage {pack.coverage_ratio:.0%} "
        f"({sum(r.covered for r in pack.coverage)}/{len(pack.coverage)} expected controls mapped)"
    )
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    builder = PolicyBuilder(template_dirs=args.templates or ())
    print("Frameworks")
    for fw in builder.frameworks:
        print(
            f"  {fw.short_name:<12} {fw.name} [{fw.edition}]  aliases: {', '.join(fw.aliases[:3])}"
        )
    print("\nPolicy types")
    for t in builder.templates:
        reqs = sum(len(s.requirements) for s in t.sections)
        print(f"  {t.policy_type:<22} {t.id:<22} v{t.version}  {reqs} requirements")
    return 0


def cmd_validate(args: argparse.Namespace) -> int:
    """Render every template against every framework; report unknown controls or gaps."""
    builder = PolicyBuilder(template_dirs=args.templates or ())
    problems = 0
    for tpl in builder.templates:
        for fw in builder.frameworks:
            policy = builder.generate(fw.key, tpl.id)
            gaps = [c.control_id for c in policy.uncovered_controls]
            status = "ok" if not gaps else f"missing {', '.join(gaps)}"
            problems += bool(gaps)
            print(
                f"{tpl.id:<22} {fw.short_name:<12} {len(policy.control_mappings):>3} controls  {status}"
            )
    return 1 if problems and args.strict else 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="policyforge",
        description="Generate framework-mapped security policy templates (not legal advice).",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    def common(p: argparse.ArgumentParser) -> None:
        p.add_argument(
            "--framework", "-f", required=True, help="e.g. ISO27001, 'SOC 2', NIST CSF, CIS, GDPR"
        )
        p.add_argument("--org", dest="org_name", help="organization name")
        p.add_argument("--owner", help="policy owner (role or name)")
        p.add_argument("--approver", help="approving body")
        p.add_argument("--profile", help="organization profile TOML ([organization], [parameters])")
        p.add_argument("--param", action="append", metavar="NAME=VALUE", help="template parameter")
        p.add_argument("--effective-date", help="YYYY-MM-DD (default: today)")
        p.add_argument("--policy-version", default="1.0")
        p.add_argument("--templates", action="append", help="extra template directory")

    g = sub.add_parser("generate", help="render one policy")
    common(g)
    g.add_argument("--type", "-t", dest="policy_type", required=True, help="e.g. 'Access Control'")
    g.add_argument("--output", "-o", help="output file; '-' or omitted prints to stdout")
    g.add_argument("--format", choices=OUTPUT_FORMATS, help="override format inferred from suffix")
    g.set_defaults(func=cmd_generate)

    pk = sub.add_parser(
        "pack", help="render every policy type for a framework plus a coverage index"
    )
    common(pk)
    pk.add_argument("--output", "-o", default="policies-out")
    pk.add_argument(
        "--formats", type=_formats, default=("md",), help="comma list: md,html,json,pdf,docx"
    )
    pk.set_defaults(func=cmd_pack)

    ls = sub.add_parser("list", help="list frameworks and policy types")
    ls.add_argument("--templates", action="append")
    ls.set_defaults(func=cmd_list)

    v = sub.add_parser("validate", help="render all templates x frameworks and report control gaps")
    v.add_argument("--templates", action="append")
    v.add_argument(
        "--strict", action="store_true", help="exit 1 when an expected control is not mapped"
    )
    v.set_defaults(func=cmd_validate)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return int(args.func(args))
    except PolicyForgeError as exc:
        print(f"policyforge: error: {exc}", file=sys.stderr)
        return 2
