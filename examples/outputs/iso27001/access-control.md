# Access Control Policy

**Brightpath Cloud (sample)** · ISO/IEC 27001:2022 · Policy version 1.0

> **Template notice.** This document is a policy template produced with PolicyForge. It is not legal advice, not a certification or attestation, and not a substitute for qualified counsel or an auditor. Review and adapt every statement to your organization, systems and obligations before approval.

## Document control

| Field | Value |
|---|---|
| Document ID | BPC-POL-AC |
| Policy owner | Chief Information Security Officer |
| Approved by | Executive Risk Committee |
| Classification | Internal |
| Effective date | 2026-12-01 |
| Next scheduled review | 2027-12-01 |
| Framework | ISO/IEC 27001:2022 (Annex A controls) |
| Template | `access-control` v2026.1 |

This policy sets the rules Brightpath Cloud (sample) follows to grant, use, review and remove access to information and systems, so that every person and service has only the access their role requires.

## 1. Purpose

Unauthorized or excessive access is one of the most common causes of data exposure. This policy establishes how Brightpath Cloud (sample) applies least privilege, need-to-know and segregation of duties to its information assets, and how it proves that access remains appropriate over time.

## 2. Scope

This policy applies to all workforce members, contractors and third parties who access Brightpath Cloud (sample) information, and to every system that stores or processes it: production and corporate applications, cloud accounts, infrastructure, databases, endpoints, source code repositories and SaaS tools. It covers human, service, shared and emergency accounts.

## 3. Roles and responsibilities

| Role | Responsibilities |
|---|---|
| Policy owner (Chief Information Security Officer) | Maintains this policy, approves exceptions, and reports access review results to the Executive Risk Committee. |
| System owners | Define roles and entitlements for their systems, approve access requests and complete access reviews on schedule. |
| IT and identity operations | Provision and remove accounts through the approved workflow, operate the identity provider and keep access records. |
| People managers | Request access that matches job duties and notify HR and IT promptly of role changes and departures. |
| All users | Protect their credentials, use access only for authorized purposes and report suspected misuse. |

## 4. Policy requirements

Requirements use **must** for mandatory statements. Control references point to ISO 27001.

### 4.1 Access principles

- **AC-1.1** Access must be granted on the basis of least privilege and business need-to-know, using documented roles wherever a system supports them. *(ISO 27001: A.5.15, A.8.3)*
- **AC-1.2** Conflicting duties, such as requesting and approving one's own access or developing and deploying unreviewed code to production, must be separated or covered by a documented compensating control. *(ISO 27001: A.5.3)*
- **AC-1.3** Each system must have a named system owner who is accountable for approving and reviewing access to it. *(ISO 27001: A.5.9, A.5.15)*

### 4.2 Account lifecycle

- **AC-2.1** Every account must be uniquely attributable to one person or one service. Shared accounts are prohibited unless an exception records the owner, purpose and compensating monitoring. *(ISO 27001: A.5.16)*
- **AC-2.2** Access must be requested through the approved workflow, approved by the system owner or delegate, and recorded before it is provisioned. *(ISO 27001: A.5.18)*
- **AC-2.3** When a person changes role, access that is no longer required must be removed within ten business days of the change. *(ISO 27001: A.5.18, A.6.5)*
- **AC-2.4** All access for departing workforce members and third parties must be revoked within 4 hours of the departure being recorded, and immediately for involuntary terminations. *(ISO 27001: A.5.18, A.6.5)*
- **AC-2.5** Accounts inactive for 45 days must be disabled automatically or through a documented monthly check. *(ISO 27001: A.5.18)*

### 4.3 Authentication

- **AC-3.1** Multi-factor authentication must be enforced for remote access, for all administrative access, for access to production environments and for every internet-facing application that holds non-public data. *(ISO 27001: A.8.5)*
- **AC-3.2** Where passwords are used they must be at least 14 characters, checked against known-compromised password lists, and never shared, written in plain text or reused across systems. Periodic forced rotation is not required unless compromise is suspected. *(ISO 27001: A.5.17)*
- **AC-3.3** Workforce access must be federated through the central identity provider wherever a system supports single sign-on. *(ISO 27001: A.5.16, A.8.5)*
- **AC-3.4** Interactive sessions must lock or terminate after 15 minutes of inactivity. *(ISO 27001: A.8.5)*

### 4.4 Privileged access

- **AC-4.1** Administrative privileges must be assigned to dedicated administrative accounts separate from the person's everyday account, and granted just-in-time where the platform supports it. *(ISO 27001: A.8.2)*
- **AC-4.2** Privileged activity must be logged to a system the administrator cannot alter, and the logs must be retained in line with the logging standard. *(ISO 27001: A.8.15)*
- **AC-4.3** Emergency (break-glass) accounts must be sealed, monitored for any use, and have their credentials rotated after each use. *(ISO 27001: A.8.2, A.5.17)*

### 4.5 Access reviews

- **AC-5.1** System owners must recertify standard user access quarterly and privileged access monthly. Access that is not recertified must be removed. *(ISO 27001: A.5.18)*
- **AC-5.2** Review evidence, including reviewer, date, decisions and completed removals, must be retained for at least the audit period. *(ISO 27001: A.5.18)*

## 5. Framework alignment

Annex A access controls are selected through the risk treatment process and recorded in the Statement of Applicability. Keep evidence of access requests, approvals, reviews and removals; certification auditors sample these records.

| Control | Description | Addressed by |
|---|---|---|
| A.5.3 | Conflicting duties are separated | AC-1.2 |
| A.5.9 | Information and associated assets are inventoried with owners | AC-1.3 |
| A.5.15 | Rules for physical and logical access are set by business need | AC-1.1, AC-1.3 |
| A.5.16 | Identities are managed across their full lifecycle | AC-2.1, AC-3.3 |
| A.5.17 | Authentication information is allocated and handled securely | AC-3.2, AC-4.3 |
| A.5.18 | Access rights are provisioned, reviewed, changed and removed | AC-2.2, AC-2.3, AC-2.4, AC-2.5, AC-5.1, AC-5.2 |
| A.6.5 | Security duties continue after termination or change of role | AC-2.3, AC-2.4 |
| A.8.2 | Privileged access rights are restricted and managed | AC-4.1, AC-4.3 |
| A.8.3 | Access to information is restricted per access policy | AC-1.1 |
| A.8.5 | Secure authentication is implemented | AC-3.1, AC-3.3, AC-3.4 |
| A.8.15 | Activity logs are produced, protected and analysed | AC-4.2 |

*Control identifiers refer to ISO/IEC 27001:2022 Annex A. Descriptions are short PolicyForge paraphrases, not the standard's text; consult the licensed standard and ISO/IEC 27002 for authoritative wording and guidance.*

## 6. Exceptions

Exceptions must be requested in writing, state the business reason, the risk, compensating controls and an expiry date of no more than twelve months, and be approved by the Chief Information Security Officer. Approved exceptions are recorded in the risk register and re-evaluated before they expire.

## 7. Enforcement

Violations may lead to removal of access and disciplinary action up to and including termination of employment or contract, in line with applicable law and Brightpath Cloud (sample) HR procedures. Suspected misuse of access must be reported as a security incident.

## 8. Review and maintenance

The policy owner reviews this policy at least every 12 months (next review: 2027-12-01) and also when any of the following occurs:

- A significant change to the identity provider, core systems or organizational structure.
- A security incident involving misuse of credentials or access.
- A material change in legal, regulatory or contractual obligations.
- Findings from an internal or external audit related to access.

## 9. Definitions

| Term | Definition |
|---|---|
| Least privilege | Granting only the minimum access needed to perform an authorized task. |
| Privileged access | Access that can change system configuration, security settings, other users' access or large volumes of data. |
| Break-glass account | A tightly controlled account reserved for emergencies when normal administrative access is unavailable. |

## 10. Related documents

- Incident Response Policy
- Remote Access Policy
- Vendor Management Policy
- Logging and Monitoring Standard

## Approval and revision history

| Version | Date | Author | Approved by | Summary of changes |
|---|---|---|---|---|
| 1.0 | 2026-12-01 | Chief Information Security Officer | Executive Risk Committee | Initial issue from template `access-control` v2026.1 |
