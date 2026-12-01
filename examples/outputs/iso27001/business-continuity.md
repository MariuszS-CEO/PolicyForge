# Business Continuity Policy

**Brightpath Cloud (sample)** · ISO/IEC 27001:2022 · Policy version 1.0

> **Template notice.** This document is a policy template produced with PolicyForge. It is not legal advice, not a certification or attestation, and not a substitute for qualified counsel or an auditor. Review and adapt every statement to your organization, systems and obligations before approval.

## Document control

| Field | Value |
|---|---|
| Document ID | BPC-POL-BC |
| Policy owner | Chief Information Security Officer |
| Approved by | Executive Risk Committee |
| Classification | Internal |
| Effective date | 2026-12-01 |
| Next scheduled review | 2027-12-01 |
| Framework | ISO/IEC 27001:2022 (Annex A controls) |
| Template | `business-continuity` v2026.1 |

This policy sets how Brightpath Cloud (sample) keeps critical services running, or restores them within agreed targets, when people, sites, technology or suppliers are disrupted.

## 1. Purpose

Disruptions are inevitable; extended outages are not. This policy ensures that Brightpath Cloud (sample) knows which services matter most, sets recovery targets for them, maintains tested plans and backups, and keeps information security in place during a disruption.

## 2. Scope

This policy applies to all business processes, production and corporate systems, facilities, key personnel and critical suppliers of Brightpath Cloud (sample). It covers business continuity, IT disaster recovery and crisis management.

## 3. Roles and responsibilities

| Role | Responsibilities |
|---|---|
| Policy owner (Chief Information Security Officer) | Owns the continuity program, approves recovery targets with the Executive Risk Committee, and reports test results and gaps. |
| Crisis management team | Declares a disruption, makes priority decisions, authorizes plan activation and coordinates communications. |
| Service and process owners | Maintain continuity and recovery plans for their services, keep dependencies current and take part in tests. |
| Infrastructure and platform teams | Operate backups, redundancy and failover capabilities so that recovery targets can be met. |

## 4. Policy requirements

Requirements use **must** for mandatory statements. Control references point to ISO 27001.

### 4.1 Business impact analysis

- **BC-1.1** A business impact analysis must be performed annually to identify critical services, their dependencies, the impact of disruption over time, and their maximum tolerable downtime. *(ISO 27001: A.5.30)*
- **BC-1.2** Each critical service must have an approved recovery time objective and recovery point objective. Unless approved otherwise, tier-1 services target an RTO of 2 hours and an RPO of 5 minutes. *(ISO 27001: A.5.30, A.8.14)*

### 4.2 Plans and resilience

- **BC-2.1** Documented continuity and disaster recovery plans must exist for every critical service, describing activation criteria, roles, recovery steps, communication and return to normal operations. *(ISO 27001: A.5.29, A.5.30)*
- **BC-2.2** Critical systems must be designed with redundancy appropriate to their RTO, such as multi-zone deployment, so that a single failure does not cause an outage beyond target. *(ISO 27001: A.8.14)*
- **BC-2.3** Security controls, including access control, logging and encryption, must remain in force during a disruption and recovery. Any temporary relaxation must be approved and reversed. *(ISO 27001: A.5.29)*
- **BC-2.4** Plans must remain accessible during an outage of primary systems, for example through an offline or independently hosted copy. *(ISO 27001: A.5.29)*

### 4.3 Backups

- **BC-3.1** Backups of critical data and system configurations must be automated, encrypted, and kept at a frequency that meets the RPO. *(ISO 27001: A.8.13)*
- **BC-3.2** At least one backup copy must be logically isolated or immutable, so that ransomware or a compromised administrator account cannot delete or encrypt it. *(ISO 27001: A.8.13)*
- **BC-3.3** Restores must be tested quarterly and the integrity of restored data verified, with results recorded. *(ISO 27001: A.8.13)*

### 4.4 Testing and improvement

- **BC-4.1** Disaster recovery capabilities for tier-1 services must be tested annually through failover or full recovery exercises, and continuity plans through at least an annual tabletop exercise. *(ISO 27001: A.5.30)*
- **BC-4.2** Test results that miss an RTO or RPO must generate corrective actions with owners and due dates, tracked to completion and reported to the Executive Risk Committee. *(ISO 27001: A.5.30, A.5.35)*
- **BC-4.3** Dependencies on critical suppliers must be reflected in plans and tests, and suppliers' own continuity arrangements reviewed through the Vendor Management Policy. *(ISO 27001: A.5.21, A.5.30)*

### 4.5 Crisis communication

- **BC-5.1** A crisis communication plan must define how employees, customers, regulators and other stakeholders are informed during a disruption, including out-of-band contact methods. *(ISO 27001: A.5.29)*

## 5. Framework alignment

The ISMS expects security to continue during disruption, not only services to be restored. A full business continuity management system is a separate discipline; this policy covers the security-relevant core.

| Control | Description | Addressed by |
|---|---|---|
| A.5.21 | Supply chain (ICT) security risks are managed | BC-4.3 |
| A.5.29 | Security is maintained during disruption | BC-2.1, BC-2.3, BC-2.4, BC-5.1 |
| A.5.30 | ICT readiness supports business continuity objectives | BC-1.1, BC-1.2, BC-2.1, BC-4.1, BC-4.2, BC-4.3 |
| A.5.35 | Security approach is independently reviewed | BC-4.2 |
| A.8.13 | Backups are maintained and tested | BC-3.1, BC-3.2, BC-3.3 |
| A.8.14 | Processing facilities have sufficient redundancy | BC-1.2, BC-2.2 |

*Control identifiers refer to ISO/IEC 27001:2022 Annex A. Descriptions are short PolicyForge paraphrases, not the standard's text; consult the licensed standard and ISO/IEC 27002 for authoritative wording and guidance.*

## 6. Exceptions

Services may operate temporarily without an approved plan or tested recovery only with a documented exception approved by the Chief Information Security Officer, a remediation date and, for tier-1 services, notification to the Executive Risk Committee.

## 7. Enforcement

Service owners who fail to maintain or test plans are reported to the Executive Risk Committee. Missing recovery capabilities for critical services are recorded as risks in the risk register.

## 8. Review and maintenance

The policy owner reviews this policy at least every 12 months (next review: 2027-12-01) and also when any of the following occurs:

- Activation of a continuity or disaster recovery plan.
- A test that misses recovery targets.
- Significant changes to critical services, hosting architecture, sites or key suppliers.

## 9. Definitions

| Term | Definition |
|---|---|
| RTO | Recovery time objective: the target time to restore a service after a disruption. |
| RPO | Recovery point objective: the maximum acceptable amount of data loss, measured in time. |
| Business impact analysis | An assessment of how a disruption to each process or service affects the organization over time. |

## 10. Related documents

- Incident Response Policy
- Vendor Management Policy
- Backup Standard
- Crisis Communication Plan

## Approval and revision history

| Version | Date | Author | Approved by | Summary of changes |
|---|---|---|---|---|
| 1.0 | 2026-12-01 | Chief Information Security Officer | Executive Risk Committee | Initial issue from template `business-continuity` v2026.1 |
