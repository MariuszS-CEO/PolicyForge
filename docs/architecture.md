# Architecture

PolicyForge is a small, dependency-free core with optional renderers. Policy content lives in data
files, not in Python, so compliance specialists can review and change it without touching code.

```mermaid
flowchart LR
    subgraph Inputs
        A["Caller<br/>PolicyBuilder.generate()"]
        B["CLI<br/>policyforge generate / pack"]
        P["Organization profile<br/>(TOML)"]
    end
    subgraph Catalogs["Versioned catalogs (package data)"]
        T["Policy templates<br/>data/policies/*.toml"]
        F["Framework catalogs<br/>data/frameworks/*.toml"]
        U["Custom template dirs<br/>(optional)"]
    end
    subgraph Core
        R["Resolver<br/>aliases for frameworks and policy types"]
        E["Renderer<br/>strict placeholders, parameters,<br/>framework-specific requirements"]
        M["Mapper<br/>control mappings + coverage"]
    end
    subgraph Outputs
        O1["Policy / PolicyPack<br/>typed dataclasses"]
        O2["Markdown, HTML, JSON"]
        O3["PDF (reportlab)<br/>DOCX (python-docx)"]
    end
    A --> R
    B --> R
    P --> B
    T --> R
    U --> R
    F --> R
    R --> E --> M --> O1
    O1 --> O2
    O1 --> O3
```

## Modules

| Module | Responsibility |
|---|---|
| `policyforge.builder` | `PolicyBuilder`: resolves inputs, merges parameters, renders a `Policy`, builds a `PolicyPack` with a coverage matrix. |
| `policyforge.templates` | Loads and validates policy templates (`schema_version = 1`), rejects unknown keys and unknown `{{ placeholders }}`. |
| `policyforge.frameworks` | Loads framework catalogs: aliases, control IDs with short labels, expected controls per policy type, alignment notes. |
| `policyforge.models` | Frozen dataclasses that form the public result contract (`Policy`, `Requirement`, `ControlRef`, `ControlMapping`, `PolicyPack`). |
| `policyforge.rendering` | Markdown, HTML and JSON with the standard library; PDF and DOCX behind the `pdf` and `docx` extras. |
| `policyforge.cli` | `generate`, `pack`, `list` and `validate` subcommands. |

## Design decisions

- **Deterministic output.** The same inputs, template version and effective date always produce the
  same Markdown, so policies can live in Git and changes can be reviewed as diffs. CI regenerates
  the committed examples and fails if they drift.
- **No network, no model calls.** Generation is pure template rendering. Nothing about your
  organization leaves the machine.
- **Fail loudly.** Unknown frameworks, policy types, parameters, placeholders, template keys or
  control IDs raise a specific `PolicyForgeError` subclass instead of producing a half-filled policy.
- **Two version numbers.** `template_version` (for example `2026.1`) tracks the wording PolicyForge
  ships; `policy_version` (for example `1.0`) is your own document version. Both appear in every
  output.
- **Original language only.** Templates contain policy statements written for this project. Framework
  files carry control identifiers and short paraphrased labels, never standard text.

## Stability

The following are covered by semantic versioning from 1.0: the `PolicyBuilder.generate()` and
`generate_all()` signatures, the public dataclass fields, the CLI flags, and template
`schema_version = 1`. Template wording may improve in minor releases; each such change bumps the
template's `version` and is listed in the changelog.
