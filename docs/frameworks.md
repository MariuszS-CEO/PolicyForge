# Frameworks and mapping methodology

| Key | Framework | Edition | Identifiers used |
|---|---|---|---|
| `soc2` | SOC 2 (AICPA Trust Services Criteria) | TSC 2017, revised points of focus 2022 | Common Criteria `CC1`-`CC9`, Availability `A1` |
| `iso27001` | ISO/IEC 27001 | 2022 | Annex A controls `A.5`-`A.8` |
| `nist_csf` | NIST Cybersecurity Framework | 2.0 (2024) | Subcategories, e.g. `PR.AA-05` |
| `cis` | CIS Critical Security Controls | v8.1 | Safeguards, e.g. `6.4` |
| `gdpr` | EU General Data Protection Regulation | Regulation (EU) 2016/679 | Articles, e.g. `Art. 33(1)` |

## How mappings are built

1. Each requirement in a policy template lists the framework identifiers it **supports**. The
   mapping is many-to-many: one requirement can support several controls and one control can be
   supported by several requirements across policies.
2. Each framework catalog lists, per policy type, the **expected** controls that a policy of that
   type should address. `policyforge validate --strict` and the test suite fail if any expected
   control is not mapped.
3. `generate_all()` unions the expected controls for all policy types and reports which policies
   address each one. This is the coverage matrix shown in `index.md` / `index.html`.

## What coverage does and does not mean

Coverage means a written policy statement exists for the control. It does not mean the control is
implemented, operating effectively, or sufficient for your risks, and it is not an audit opinion or
a certification. Auditors assess the design and operating effectiveness of controls using evidence.

## Licensing and source text

PolicyForge does not reproduce the text of ISO/IEC standards, the AICPA Trust Services Criteria, the
CIS Controls or NIST publications. Framework files contain identifiers and short paraphrased labels
written for this project so that a reader can recognise the control. Obtain the source documents from
their publishers for authoritative wording. Framework names are used only to describe compatibility;
PolicyForge is not affiliated with or endorsed by ISO, IEC, AICPA, CIS or NIST.

## Not legal advice

GDPR references show where a policy statement supports an obligation. Whether and how an obligation
applies depends on your role as controller or processor, your processing and your jurisdiction.
Confirm with qualified data protection counsel.
