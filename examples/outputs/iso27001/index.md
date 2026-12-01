# Brightpath Cloud (sample): ISO 27001 policy set

> Policy templates for review. Not legal advice and not evidence of ISO 27001 compliance.

| Policy | Document ID | Template | Requirements | Controls mapped |
|---|---|---|---|---|
| [Access Control Policy](access-control.md) | BPC-POL-AC | `access-control` v2026.1 | 17 | 11 |
| [Business Continuity Policy](business-continuity.md) | BPC-POL-BC | `business-continuity` v2026.1 | 13 | 6 |
| [Incident Response Policy](incident-response.md) | BPC-POL-IR | `incident-response` v2026.1 | 13 | 10 |
| [Remote Access Policy](remote-access.md) | BPC-POL-RA | `remote-access` v2026.1 | 10 | 12 |
| [Security Awareness Policy](security-awareness.md) | BPC-POL-SA | `security-awareness` v2026.1 | 10 | 5 |
| [Vendor Management Policy](vendor-management.md) | BPC-POL-VM | `vendor-management` v2026.1 | 11 | 6 |

## Control coverage

27 of 27 controls that PolicyForge expects this policy set to address are mapped (100%). Coverage means a policy statement exists; it says nothing about whether the control operates effectively.

| Control | Description | Policies |
|---|---|---|
| A.5.15 | Rules for physical and logical access are set by business need | Access Control |
| A.5.16 | Identities are managed across their full lifecycle | Access Control |
| A.5.17 | Authentication information is allocated and handled securely | Access Control |
| A.5.18 | Access rights are provisioned, reviewed, changed and removed | Access Control |
| A.5.19 | Supplier security risks are managed | Vendor Management |
| A.5.20 | Security requirements are agreed in supplier contracts | Remote Access, Vendor Management |
| A.5.21 | Supply chain (ICT) security risks are managed | Business Continuity, Vendor Management |
| A.5.22 | Supplier services are monitored, reviewed and changes controlled | Vendor Management |
| A.5.23 | Use of cloud services is secured across acquisition, use and exit | Vendor Management |
| A.5.24 | Incident management is planned and prepared | Incident Response |
| A.5.25 | Security events are assessed and classified | Incident Response |
| A.5.26 | Incidents are responded to under documented procedures | Incident Response |
| A.5.27 | Lessons from incidents strengthen controls | Incident Response |
| A.5.28 | Evidence related to events is identified, collected and preserved | Incident Response |
| A.5.29 | Security is maintained during disruption | Business Continuity |
| A.5.30 | ICT readiness supports business continuity objectives | Business Continuity, Vendor Management |
| A.6.3 | Personnel receive security awareness, education and training | Security Awareness |
| A.6.7 | Remote working is secured | Remote Access |
| A.6.8 | Personnel can report observed or suspected security events | Incident Response, Remote Access, Security Awareness |
| A.8.1 | User endpoint devices are protected | Remote Access |
| A.8.2 | Privileged access rights are restricted and managed | Access Control, Remote Access |
| A.8.3 | Access to information is restricted per access policy | Access Control, Remote Access |
| A.8.5 | Secure authentication is implemented | Access Control, Remote Access |
| A.8.13 | Backups are maintained and tested | Business Continuity |
| A.8.14 | Processing facilities have sufficient redundancy | Business Continuity |
| A.8.20 | Networks and network devices are secured | Remote Access |
| A.8.24 | Cryptography is used under defined rules | Remote Access |

*Control identifiers refer to ISO/IEC 27001:2022 Annex A. Descriptions are short PolicyForge paraphrases, not the standard's text; consult the licensed standard and ISO/IEC 27002 for authoritative wording and guidance.*
