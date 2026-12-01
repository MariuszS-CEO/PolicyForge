# Remote Access Policy

**Brightpath Cloud (sample)** · ISO/IEC 27001:2022 · Policy version 1.0

> **Template notice.** This document is a policy template produced with PolicyForge. It is not legal advice, not a certification or attestation, and not a substitute for qualified counsel or an auditor. Review and adapt every statement to your organization, systems and obligations before approval.

## Document control

| Field | Value |
|---|---|
| Document ID | BPC-POL-RA |
| Policy owner | Chief Information Security Officer |
| Approved by | Executive Risk Committee |
| Classification | Internal |
| Effective date | 2026-12-01 |
| Next scheduled review | 2027-12-01 |
| Framework | ISO/IEC 27001:2022 (Annex A controls) |
| Template | `remote-access` v2026.1 |

This policy sets the conditions under which workforce members and third parties may access Brightpath Cloud (sample) systems and data from outside its offices or trusted networks.

## 1. Purpose

Remote work removes the protection of a controlled office network. This policy ensures that remote connections to Brightpath Cloud (sample) are authenticated strongly, made from devices that meet security baselines, encrypted end to end and monitored.

## 2. Scope

This policy applies to every connection to Brightpath Cloud (sample) systems that does not originate from a managed office network, including access through VPN, zero-trust access brokers, virtual desktops, remote administration tools and browser access to corporate SaaS, by employees, contractors and vendors.

## 3. Roles and responsibilities

| Role | Responsibilities |
|---|---|
| Policy owner (Chief Information Security Officer) | Approves remote access technologies and exceptions, and reviews remote access risk with the Executive Risk Committee. |
| IT operations | Operates remote access platforms, enforces device posture checks and maintains configuration baselines. |
| Security operations | Monitors remote access logs for anomalies such as impossible travel and responds to alerts. |
| Remote users | Use only approved methods and devices, protect their working environment and report lost devices immediately. |

## 4. Policy requirements

Requirements use **must** for mandatory statements. Control references point to ISO 27001.

### 4.1 Approved access methods

- **RA-1.1** Remote access to internal systems must use only technologies approved by the Chief Information Security Officer, such as the corporate zero-trust access service or VPN. Personal remote-control tools and port forwarding are prohibited. *(ISO 27001: A.6.7, A.8.20)*
- **RA-1.2** All remote connections must require multi-factor authentication through the central identity provider and re-authenticate at least every 12 hours. *(ISO 27001: A.8.5)*
- **RA-1.3** Remote access must be authorized per role and grant access only to the applications needed, not to whole network segments. *(ISO 27001: A.8.3, A.8.20)*

### 4.2 Device requirements

- **RA-2.1** Devices used for remote access to non-public data must be managed by Brightpath Cloud (sample), or enrolled in an approved management program, with full-disk encryption, endpoint protection, screen lock and a supported operating system. *(ISO 27001: A.8.1)*
- **RA-2.2** Critical security patches must be installed on remote devices within 14 days of release. Non-compliant devices must be blocked by posture checks until remediated. *(ISO 27001: A.8.1)*
- **RA-2.3** Lost or stolen devices must be reported within one hour of discovery so they can be locked or wiped remotely. *(ISO 27001: A.7.9, A.6.8)*

### 4.3 Data protection while remote

- **RA-3.1** All remote traffic must be encrypted in transit with current, strong protocols. Public or shared networks may be used only through the approved encrypted access service. *(ISO 27001: A.8.24, A.8.20)*
- **RA-3.2** Remote users must prevent overlooking and eavesdropping, must not print or store confidential data on personal equipment, and must lock devices when unattended. *(ISO 27001: A.6.7, A.7.9)*

### 4.4 Third-party remote access

- **RA-4.1** Vendor remote access must be individually named, approved by the system owner, limited to the approved maintenance window, recorded, and disabled when not in use. *(ISO 27001: A.5.20, A.8.2)*

### 4.5 Monitoring

- **RA-5.1** Remote access sessions must be logged with user, device, source and time, and monitored for anomalous patterns. Logs must be retained in line with the logging standard. *(ISO 27001: A.8.15, A.8.16)*

## 5. Framework alignment

Remote working controls usually combine people, endpoint and network measures. Reference this policy from the Statement of Applicability for each control it supports.

| Control | Description | Addressed by |
|---|---|---|
| A.5.20 | Security requirements are agreed in supplier contracts | RA-4.1 |
| A.6.7 | Remote working is secured | RA-1.1, RA-3.2 |
| A.6.8 | Personnel can report observed or suspected security events | RA-2.3 |
| A.7.9 | Assets used off-premises are protected | RA-2.3, RA-3.2 |
| A.8.1 | User endpoint devices are protected | RA-2.1, RA-2.2 |
| A.8.2 | Privileged access rights are restricted and managed | RA-4.1 |
| A.8.3 | Access to information is restricted per access policy | RA-1.3 |
| A.8.5 | Secure authentication is implemented | RA-1.2 |
| A.8.15 | Activity logs are produced, protected and analysed | RA-5.1 |
| A.8.16 | Networks, systems and applications are monitored for anomalies | RA-5.1 |
| A.8.20 | Networks and network devices are secured | RA-1.1, RA-1.3, RA-3.1 |
| A.8.24 | Cryptography is used under defined rules | RA-3.1 |

*Control identifiers refer to ISO/IEC 27001:2022 Annex A. Descriptions are short PolicyForge paraphrases, not the standard's text; consult the licensed standard and ISO/IEC 27002 for authoritative wording and guidance.*

## 6. Exceptions

Exceptions, for example temporary use of an unmanaged device for a single application, require approval by the Chief Information Security Officer, must be limited to browser-isolated or read-only access where possible, and expire within 90 days.

## 7. Enforcement

Remote access that bypasses approved controls may be terminated without notice. Violations may lead to loss of remote access privileges and disciplinary or contractual action.

## 8. Review and maintenance

The policy owner reviews this policy at least every 12 months (next review: 2027-12-01) and also when any of the following occurs:

- Adoption of a new remote access technology or a change of architecture, such as moving to zero-trust access.
- A security incident involving remote access or a lost device.
- Material changes to where the workforce is located.

## 9. Definitions

| Term | Definition |
|---|---|
| Remote access | Any access to organizational systems from a network the organization does not control. |
| Posture check | An automated check of device health (encryption, patch level, endpoint protection) before access is granted. |

## 10. Related documents

- Access Control Policy
- Security Awareness Policy
- Incident Response Policy
- Acceptable Use Policy

## Approval and revision history

| Version | Date | Author | Approved by | Summary of changes |
|---|---|---|---|---|
| 1.0 | 2026-12-01 | Chief Information Security Officer | Executive Risk Committee | Initial issue from template `remote-access` v2026.1 |
