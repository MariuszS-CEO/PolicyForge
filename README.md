# PolicyForge

**Framework-mapped security and compliance policies, generated from versioned templates.**
PolicyForge turns a framework name and a policy type into a complete, reviewable policy document,
with purpose, scope, roles, numbered requirements, exceptions, review cadence and a control mapping
for SOC 2, ISO 27001, NIST CSF, CIS Controls or GDPR. Output is Markdown, HTML, JSON, PDF or Word.

[![CI](https://github.com/MariuszS-CEO/PolicyForge/actions/workflows/ci.yml/badge.svg)](https://github.com/MariuszS-CEO/PolicyForge/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.11%20%7C%203.12%20%7C%203.13-blue)
![Version](https://img.shields.io/badge/version-1.0.0-informational)
![Typed](https://img.shields.io/badge/typing-mypy%20strict-2a6db2)
![Dependencies](https://img.shields.io/badge/runtime%20dependencies-0-success)
![License](https://img.shields.io/badge/license-MIT-green)

```python
from policyforge import PolicyBuilder
builder = PolicyBuilder()
builder.generate(
    framework="ISO27001",
    policy_type="Access Control"
)
```

> [!IMPORTANT]
> PolicyForge produces **policy templates**. They are **not legal advice**, not a certification or
> attestation, and not a substitute for qualified counsel or your auditor. Review and adapt every
> statement before approval. Examples use **Brightpath Cloud (sample)**, a fictional company that is
> not the maintainer's organization.

---

## Product Vision

Every security program needs the same core policies, and most teams still write them by copying a
document from a previous employer, a consultant or a search result. The result is policies that
drift from the frameworks they are meant to satisfy, can't be diffed, and are rewritten from scratch
for every audit.

PolicyForge treats policies as code:

- **One source, many frameworks.** Each requirement is written once and mapped to SOC 2, ISO 27001,
  NIST CSF, CIS Controls and GDPR identifiers. Change the framework argument and the same policy
  shows the right control references, alignment notes and framework-specific obligations.
- **Reviewable and reproducible.** Templates are versioned TOML. The same inputs always produce the
  same Markdown, so policy changes go through pull requests like any other change.
- **Auditor-friendly structure.** Numbered, testable "must" statements, a control mapping table, a
  coverage matrix for the whole policy set, and document control fields that auditors look for.
- **Safe by design.** No network calls, no model calls, zero runtime dependencies. Unknown
  frameworks, parameters or placeholders fail loudly instead of leaving gaps in a published policy.
- **Yours to adapt.** Organization profiles, parameters (review frequencies, SLAs, RTO/RPO) and
  custom template directories that add or override built-in templates.

## Example Outputs

All examples below are committed in [`examples/outputs`](examples/outputs) and regenerated in CI, so
they always match the current templates. They use the fictional Brightpath Cloud (sample) profile in
[`examples/brightpath-profile.toml`](examples/brightpath-profile.toml).

| Output | Framework | File |
|---|---|---|
| Full policy set with coverage matrix | ISO 27001 | [`iso27001/index.md`](examples/outputs/iso27001/index.md) |
| Access Control Policy | ISO 27001 | [Markdown](examples/outputs/iso27001/access-control.md) · [PDF](examples/outputs/iso27001/access-control.pdf) · [Word](examples/outputs/iso27001/access-control.docx) |
| Incident Response Policy | ISO 27001 | [`incident-response.md`](examples/outputs/iso27001/incident-response.md) |
| Vendor Management Policy | ISO 27001 | [`vendor-management.md`](examples/outputs/iso27001/vendor-management.md) |
| Remote Access Policy | ISO 27001 | [`remote-access.md`](examples/outputs/iso27001/remote-access.md) |
| Business Continuity Policy | ISO 27001 | [`business-continuity.md`](examples/outputs/iso27001/business-continuity.md) |
| Security Awareness Policy | ISO 27001 | [`security-awareness.md`](examples/outputs/iso27001/security-awareness.md) |
| Access Control Policy | SOC 2 | [`soc2-access-control.md`](examples/outputs/cross-framework/soc2-access-control.md) |
| Incident Response Policy | NIST CSF 2.0 | [`nist-csf-incident-response.md`](examples/outputs/cross-framework/nist-csf-incident-response.md) |
| Vendor Management Policy | GDPR | [`gdpr-vendor-management.md`](examples/outputs/cross-framework/gdpr-vendor-management.md) |
| Business Continuity Policy | CIS Controls v8.1 | [`cis-business-continuity.md`](examples/outputs/cross-framework/cis-business-continuity.md) |

An excerpt from the SOC 2 Access Control Policy:

```markdown
### 4.2 Account lifecycle

- **AC-2.4** All access for departing workforce members and third parties must be revoked within
  4 hours of the departure being recorded, and immediately for involuntary terminations.
  *(SOC 2: CC6.2, CC6.3)*

## 5. Framework alignment

| Control | Description | Addressed by |
|---|---|---|
| CC6.2 | Users are registered, authorized and removed in a controlled way | AC-2.1, AC-2.2, AC-2.4, AC-2.5, AC-5.1 |
| CC6.3 | Access is role-based, least-privilege and modified or removed when needed | AC-1.1, AC-2.3, AC-2.4, AC-4.1, AC-5.1, AC-5.2 |
```

Every generated policy contains: document control (ID, owner, approver, classification, effective
and next review dates, framework, template version), purpose, scope, roles and responsibilities,
numbered requirements grouped into sections, framework alignment with a control mapping table,
exceptions, enforcement, review triggers and cadence, definitions, related documents and an approval
history table.

## Architecture Diagram

```mermaid
flowchart LR
    U["Python API<br/>PolicyBuilder.generate()"] --> R
    C["CLI<br/>policyforge generate / pack"] --> R
    P["Organization profile<br/>(TOML)"] --> C
    subgraph Catalogs["Versioned catalogs"]
        T["Policy templates<br/>6 policy types, v2026.1"]
        F["Framework catalogs<br/>SOC 2, ISO 27001, NIST CSF,<br/>CIS Controls, GDPR"]
        X["Custom templates<br/>(optional)"]
    end
    T --> R
    F --> R
    X --> R
    R["Resolver<br/>aliases and validation"] --> E["Renderer<br/>parameters, strict placeholders,<br/>framework-specific requirements"]
    E --> M["Mapper<br/>control mappings and coverage"]
    M --> O["Policy / PolicyPack<br/>typed result objects"]
    O --> MD["Markdown · HTML · JSON"]
    O --> BIN["PDF · DOCX<br/>(optional extras)"]
```

More detail, including module responsibilities and the stability contract, is in
[docs/architecture.md](docs/architecture.md).

## Installation Guide

PolicyForge requires Python 3.11 or newer and has no runtime dependencies. It is not yet published
to PyPI; install it from GitHub:

```bash
# Core: Markdown, HTML and JSON output
pip install "policyforge @ git+https://github.com/MariuszS-CEO/PolicyForge.git"

# With PDF and Word output
pip install "policyforge[pdf,docx] @ git+https://github.com/MariuszS-CEO/PolicyForge.git"
```

From a clone, for development:

```bash
git clone https://github.com/MariuszS-CEO/PolicyForge.git
cd PolicyForge
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
policyforge --version
```

| Extra | Adds | Needed for |
|---|---|---|
| `pdf` | `reportlab` | `.pdf` output |
| `docx` | `python-docx` | `.docx` output |
| `all` | both | all formats |
| `dev` | test, lint, type-check and build tools | contributing |

## Screenshots

All screenshots are real output of the current version for Brightpath Cloud (sample).

**HTML policy preview** (`policy.to_html()` or `-o policy.html`): document control, template notice,
roles and requirements.

![HTML preview of the ISO 27001 Access Control Policy](docs/screenshots/policy-html-preview.png)

**Requirements with control references**: the GDPR rendering of the Incident Response Policy adds
GDPR-only requirements such as supervisory authority notification and documenting every breach.

![GDPR Incident Response Policy requirements with article references](docs/screenshots/gdpr-incident-response.png)

**Control coverage matrix** for a full policy set (`policyforge pack --formats html`).

![ISO 27001 control coverage matrix across six policies](docs/screenshots/coverage-matrix.png)

**PDF export** (`[pdf]` extra), page 1 of
[`access-control.pdf`](examples/outputs/iso27001/access-control.pdf).

![First page of the Access Control Policy PDF](docs/screenshots/pdf-export.png)

**CLI session** with real command output.

![policyforge list, pack and generate in a terminal](docs/screenshots/cli.png)

## Roadmap

Planned work, in rough priority order. Suggestions and pull requests are welcome.

- [x] Six core policy types mapped to SOC 2, ISO 27001, NIST CSF 2.0, CIS Controls v8.1 and GDPR
- [x] Markdown, HTML, JSON, PDF and Word output; policy packs with coverage matrix
- [x] Custom template directories and organization profiles
- [ ] Publish to PyPI with trusted publishing and signed release artifacts
- [ ] More policy types: Data Classification, Acceptable Use, Change Management, Cryptography,
      Logging and Monitoring, Secure Development, Data Retention
- [ ] Additional catalogs: HIPAA Security Rule, PCI DSS 4.0, NIS2, DORA, ISO/IEC 27701
- [ ] Evidence checklist per requirement to help prepare for audits
- [ ] Machine-readable mapping export (CSV and OSCAL) for GRC tooling
- [ ] Template diff report between versions to support annual policy reviews
- [ ] Localized templates (German, French, Spanish, Polish)

---

## Usage

### Python API

```python
from datetime import date
from policyforge import PolicyBuilder

builder = PolicyBuilder(
    organization={
        "name": "Brightpath Cloud (sample)",
        "owner": "Chief Information Security Officer",
        "approver": "Executive Risk Committee",
        "document_prefix": "BPC",
    },
)

policy = builder.generate(
    framework="SOC 2",                     # or "soc2", "ISO 27001", "NIST CSF", "CIS", "GDPR"
    policy_type="Incident Response",       # or "Incident Response Policy", "incident-response", "IR"
    effective_date=date(2026, 12, 1),
    policy_version="1.0",
    parameters={"sev1_response_minutes": "15"},
)

policy.title                 # 'Incident Response Policy'
policy.document_id           # 'BPC-POL-IR'
policy.control_ids           # ('CC2.2', 'CC2.3', 'CC4.1', 'CC7.2', ...)
policy.requirements[0].text  # first numbered requirement
policy.write("incident-response.md")      # format inferred from suffix: .md .html .json .pdf .docx

pack = builder.generate_all("ISO27001")   # every policy type plus a coverage matrix
pack.coverage_ratio                       # 1.0
pack.write("policies/", formats=("md", "html", "pdf"))
```

`generate()` returns a frozen `Policy` dataclass. Its fields (`sections`, `requirements`,
`control_mappings`, `roles`, `framework`, `organization`, versions and dates) are the stable public
contract. See [`examples/quickstart.py`](examples/quickstart.py).

### Command line

```bash
policyforge list
policyforge generate -f ISO27001 -t "Access Control" --org "Brightpath Cloud (sample)" -o access-control.md
policyforge generate -f GDPR -t "Vendor Management" --param vendor_breach_notice_hours=24 -o vendors.pdf
policyforge pack -f "NIST CSF" --profile examples/brightpath-profile.toml -o policies/ --formats md,html
policyforge validate --strict
```

## Supported frameworks and policy types

| Framework | Accepted names (examples) | Edition |
|---|---|---|
| SOC 2 | `SOC2`, `SOC 2`, `soc-2`, `TSC` | AICPA TSC 2017, revised points of focus 2022 |
| ISO 27001 | `ISO27001`, `iso27001`, `ISO 27001`, `ISO/IEC 27001` | 2022, Annex A |
| NIST CSF | `NIST CSF`, `CSF`, `CSF 2.0` | 2.0 |
| CIS Controls | `CIS`, `CIS Controls`, `CIS v8` | v8.1 |
| GDPR | `GDPR`, `EU GDPR` | Regulation (EU) 2016/679 |

| Policy type | Template | Requirements | Key parameters |
|---|---|---|---|
| Access Control | `access-control` | 17 (+1 GDPR) | `access_review_frequency`, `deprovision_sla`, `inactive_account_days`, `min_password_length` |
| Incident Response | `incident-response` | 13 (+2 GDPR) | `sev1_response_minutes`, `exercise_frequency`, `postmortem_days`, `reporting_channel` |
| Vendor Management | `vendor-management` | 11 (+2 GDPR) | `critical_review_frequency`, `vendor_breach_notice_hours` |
| Remote Access | `remote-access` | 10 (+1 GDPR) | `max_session_hours`, `patch_days`, `third_party_access_window` |
| Business Continuity | `business-continuity` | 13 | `tier1_rto`, `tier1_rpo`, `restore_test_frequency`, `dr_test_frequency` |
| Security Awareness | `security-awareness` | 10 (+1 GDPR) | `onboarding_days`, `refresher_frequency`, `phishing_frequency`, `completion_target` |

How mappings are chosen, and what coverage does and does not mean, is described in
[docs/frameworks.md](docs/frameworks.md).

## How templates work

Templates are TOML files in [`src/policyforge/data/policies`](src/policyforge/data/policies). Each
requirement is written once and lists the control identifiers it supports in each framework:

```toml
[[sections.requirements]]
id = "AC-3.1"
text = "Multi-factor authentication must be enforced for remote access, for all administrative access, ..."
controls = { iso27001 = ["A.8.5"], soc2 = ["CC6.1", "CC6.6"], nist_csf = ["PR.AA-03"], cis = ["6.3", "6.4", "6.5"], gdpr = ["Art. 32(1)(b)"] }
```

Framework catalogs in [`src/policyforge/data/frameworks`](src/policyforge/data/frameworks) define
aliases, short control labels, the controls each policy type is expected to cover, and alignment
notes. Text supports `{{ organization }}`, `{{ owner }}`, `{{ approver }}` and declared parameters;
anything else is rejected. Add your own templates with `PolicyBuilder(template_dirs=[...])` or
`--templates`. The full schema is in [docs/authoring-templates.md](docs/authoring-templates.md).

Framework catalogs contain identifiers and short paraphrased labels only. PolicyForge does not
reproduce text from ISO, AICPA, CIS or NIST publications and is not affiliated with those bodies.

## Testing and CI

```bash
pytest --cov              # 98 tests: every policy type x every framework, renderers, CLI, template integrity
ruff check . && ruff format --check .
mypy                      # strict
policyforge validate --strict
python -m build           # sdist and wheel
```

[GitHub Actions](.github/workflows/ci.yml) runs lint and strict type checks, the test suite on Python
3.11 to 3.13 (plus Windows and macOS), a drift check that regenerates the committed examples, and a
build job that installs the wheel in a clean environment and renders a full policy pack in every
format.

## Contributing and security

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md). Changes are listed in
[CHANGELOG.md](CHANGELOG.md).

## License

[MIT](LICENSE) © 2026 MariuszS-CEO. Generated policy documents are yours to adapt and use. They are
templates, not legal advice; you remain responsible for the policies you approve.
