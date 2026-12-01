# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/). Template wording versions (`2026.1`) are tracked
separately and listed under each release.

## [Unreleased]

## [1.0.0] - 2026-12-01

### Added

- `PolicyBuilder.generate(framework, policy_type, ...)` with typed, frozen `Policy` results.
- `PolicyBuilder.generate_all(framework)` returning a `PolicyPack` with a control coverage matrix.
- Framework catalogs for SOC 2, ISO/IEC 27001:2022, NIST CSF 2.0, CIS Controls v8.1 and GDPR, with
  case- and punctuation-insensitive aliases.
- Policy templates, version `2026.1`: Access Control, Incident Response, Vendor Management, Remote
  Access, Business Continuity and Security Awareness.
- Framework-conditional requirements (for example GDPR breach notification and processor contracts).
- Organization metadata, template parameters and organization profile files.
- Custom template directories that can add or override built-in templates.
- Markdown, HTML and JSON output; PDF (`[pdf]` extra) and DOCX (`[docx]` extra) output.
- `policyforge` CLI with `generate`, `pack`, `list` and `validate --strict`.
- Test suite covering every policy type for every framework, strict mypy, ruff, and CI that builds
  and smoke-tests the wheel.

[Unreleased]: https://github.com/MariuszS-CEO/PolicyForge/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/MariuszS-CEO/PolicyForge/releases/tag/v1.0.0
