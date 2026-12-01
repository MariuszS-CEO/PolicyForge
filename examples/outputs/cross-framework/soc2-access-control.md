# Access Control Policy

**Brightpath Cloud (sample)** · SOC 2 (AICPA Trust Services Criteria) · Policy version 1.0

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
| Framework | SOC 2 (AICPA Trust Services Criteria) (TSC 2017, revised points of focus 2022) |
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

Requirements use **must** for mandatory statements. Control references point to SOC 2.

### 4.1 Access principles

- **AC-1.1** Access must be granted on the basis of least privilege and business need-to-know, using documented roles wherever a system supports them. *(SOC 2: CC6.1, CC6.3)*
- **AC-1.2** Conflicting duties, such as requesting and approving one's own access or developing and deploying unreviewed code to production, must be separated or covered by a documented compensating control. *(SOC 2: CC5.1)*
- **AC-1.3** Each system must have a named system owner who is accountable for approving and reviewing access to it. *(SOC 2: CC6.1)*

### 4.2 Account lifecycle

- **AC-2.1** Every account must be uniquely attributable to one person or one service. Shared accounts are prohibited unless an exception records the owner, purpose and compensating monitoring. *(SOC 2: CC6.2)*
- **AC-2.2** Access must be requested through the approved workflow, approved by the system owner or delegate, and recorded before it is provisioned. *(SOC 2: CC6.2)*
- **AC-2.3** When a person changes role, access that is no longer required must be removed within ten business days of the change. *(SOC 2: CC6.3)*
- **AC-2.4** All access for departing workforce members and third parties must be revoked within 4 hours of the departure being recorded, and immediately for involuntary terminations. *(SOC 2: CC6.2, CC6.3)*
- **AC-2.5** Accounts inactive for 45 days must be disabled automatically or through a documented monthly check. *(SOC 2: CC6.2)*

### 4.3 Authentication

- **AC-3.1** Multi-factor authentication must be enforced for remote access, for all administrative access, for access to production environments and for every internet-facing application that holds non-public data. *(SOC 2: CC6.1, CC6.6)*
- **AC-3.2** Where passwords are used they must be at least 14 characters, checked against known-compromised password lists, and never shared, written in plain text or reused across systems. Periodic forced rotation is not required unless compromise is suspected. *(SOC 2: CC6.1)*
- **AC-3.3** Workforce access must be federated through the central identity provider wherever a system supports single sign-on. *(SOC 2: CC6.1)*
- **AC-3.4** Interactive sessions must lock or terminate after 15 minutes of inactivity. *(SOC 2: CC6.1)*

### 4.4 Privileged access

- **AC-4.1** Administrative privileges must be assigned to dedicated administrative accounts separate from the person's everyday account, and granted just-in-time where the platform supports it. *(SOC 2: CC6.1, CC6.3)*
- **AC-4.2** Privileged activity must be logged to a system the administrator cannot alter, and the logs must be retained in line with the logging standard. *(SOC 2: CC7.2)*
- **AC-4.3** Emergency (break-glass) accounts must be sealed, monitored for any use, and have their credentials rotated after each use. *(SOC 2: CC6.1)*

### 4.5 Access reviews

- **AC-5.1** System owners must recertify standard user access quarterly and privileged access monthly. Access that is not recertified must be removed. *(SOC 2: CC6.2, CC6.3)*
- **AC-5.2** Review evidence, including reviewer, date, decisions and completed removals, must be retained for at least the audit period. *(SOC 2: CC6.3, CC4.1)*

## 5. Framework alignment

Auditors typically sample new hires, terminations and access reviews across the audit period. Make sure ticketing and identity-provider records can show each step required here with dates.

| Control | Description | Addressed by |
|---|---|---|
| CC4.1 | Ongoing and separate evaluations confirm controls are present and functioning | AC-5.2 |
| CC5.1 | Control activities are selected to mitigate risks, including segregation of duties | AC-1.2 |
| CC6.1 | Logical access security over protected information assets | AC-1.1, AC-1.3, AC-3.1, AC-3.2, AC-3.3, AC-3.4, AC-4.1, AC-4.3 |
| CC6.2 | Users are registered, authorized and removed in a controlled way | AC-2.1, AC-2.2, AC-2.4, AC-2.5, AC-5.1 |
| CC6.3 | Access is role-based, least-privilege and modified or removed when needed | AC-1.1, AC-2.3, AC-2.4, AC-4.1, AC-5.1, AC-5.2 |
| CC6.6 | Protections against threats from outside system boundaries | AC-3.1 |
| CC7.2 | System components are monitored for anomalies indicating threats | AC-4.2 |

*Identifiers refer to the AICPA Trust Services Criteria (Common Criteria and Availability). Descriptions are short PolicyForge paraphrases. A policy supports, but does not by itself demonstrate, a criterion; your auditor tests the design and operating effectiveness of controls.*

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
