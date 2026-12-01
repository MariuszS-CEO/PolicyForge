# Authoring templates

Built-in templates live in `src/policyforge/data/policies/`. You can add or override templates
without forking by pointing PolicyForge at your own directory:

```python
builder = PolicyBuilder(template_dirs=["./policy-templates"])
```

```bash
policyforge generate -f "SOC 2" -t "Acceptable Use" --templates ./policy-templates
```

A template whose `id` matches a built-in replaces it, which is how teams keep house wording while
still receiving framework catalog updates. See
[`examples/custom-templates/acceptable_use.toml`](../examples/custom-templates/acceptable_use.toml)
for a complete small example.

## Schema (version 1)

| Key | Required | Notes |
|---|---|---|
| `schema_version` | yes | Must be `1`. |
| `id` | yes | Stable slug, used for file names and to override built-ins. |
| `code` | yes | Short prefix for document and requirement IDs (`AC`, `IR`, ...). |
| `title` | yes | Ends with "Policy". The policy type is the title without that word. |
| `version` | yes | Template version, e.g. `2026.1`. Bump it whenever wording changes. |
| `aliases` | no | Extra names accepted by `generate()`. |
| `summary`, `purpose`, `scope`, `exceptions`, `enforcement` | yes | Text with optional placeholders. |
| `related` | no | Related document names. |
| `[parameters.<name>]` | no | `default` and `description`; referenced as `{{ name }}`. |
| `[[roles]]` | yes | `role`, `responsibilities`. |
| `[[sections]]` | yes | `id` (`<code>-<n>`), `title`, and `[[sections.requirements]]`. |
| `[[sections.requirements]]` | yes | `id` (`<section>.<n>`), `text`, `controls`, optional `frameworks`. |
| `[review]` | no | `cadence_months` (default 12) and `triggers`. |
| `[[definitions]]` | no | `term`, `definition`. |

TOML tip: keep all top-level string keys **above** the first `[table]` header. Anything written
after a table header belongs to that table; PolicyForge rejects unknown keys so this mistake is
caught immediately.

## Placeholders

Available everywhere: `{{ organization }}`, `{{ owner }}`, `{{ approver }}`, `{{ framework }}`,
`{{ review_cadence_months }}`, plus every declared parameter. Any other name is an error.

## Control mappings

```toml
controls = { iso27001 = ["A.5.15"], soc2 = ["CC6.1"], nist_csf = ["PR.AA-05"], cis = ["6.8"], gdpr = ["Art. 32(1)(b)"] }
```

Keys are framework keys (`iso27001`, `soc2`, `nist_csf`, `cis`, `gdpr`). Every ID must exist in the
framework catalog. A requirement with `frameworks = ["gdpr"]` is included only when rendering for
those frameworks, which is how GDPR-specific obligations such as breach notification to a supervisory
authority appear only in GDPR output.

## Writing guidance

- Write each requirement as one testable statement using "must". An auditor should be able to ask
  for evidence of it.
- Use parameters for numbers an organization will reasonably change (review frequency, SLAs, RTO).
- Do not paste text from ISO, AICPA, CIS, NIST or other licensed or copyrighted documents. Reference
  the control ID and write your own statement.
- Run `policyforge validate --strict --templates <dir>` and `pytest` before opening a pull request.
