# Contributing to PolicyForge

Thanks for helping improve PolicyForge. Contributions from security, compliance and engineering
practitioners are all welcome: new templates, better wording, mapping corrections, renderers and
bug fixes.

## Development setup

```bash
git clone https://github.com/MariuszS-CEO/PolicyForge.git
cd PolicyForge
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
make check        # ruff, mypy --strict, pytest, policyforge validate --strict
```

## Changing templates or mappings

- Write original policy language. Never paste text from ISO, AICPA, CIS, NIST or any other
  copyrighted or licensed document. Reference control identifiers instead.
- Bump the template `version` whenever wording changes, and add a line to `CHANGELOG.md`.
- For a mapping change, explain in the pull request why the requirement supports the control.
- Regenerate examples with `make examples` and commit the result; CI fails if they drift.
- See [docs/authoring-templates.md](docs/authoring-templates.md) for the template schema.

## Pull requests

- Keep pull requests focused, with tests for behaviour changes.
- Public API changes (`PolicyBuilder`, result dataclasses, CLI flags, template schema) need a note
  in the changelog and must stay backwards compatible within a major version.
- By contributing you agree that your contribution is licensed under the MIT License.

## Reporting issues

Use GitHub issues for bugs, mapping questions and template requests. For security vulnerabilities in
the code, follow [SECURITY.md](SECURITY.md) instead.
