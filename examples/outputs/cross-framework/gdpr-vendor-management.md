# Vendor Management Policy

**Brightpath Cloud (sample)** · EU General Data Protection Regulation · Policy version 1.0

> **Template notice.** This document is a policy template produced with PolicyForge. It is not legal advice, not a certification or attestation, and not a substitute for qualified counsel or an auditor. Review and adapt every statement to your organization, systems and obligations before approval.

## Document control

| Field | Value |
|---|---|
| Document ID | BPC-POL-VM |
| Policy owner | Chief Information Security Officer |
| Approved by | Executive Risk Committee |
| Classification | Internal |
| Effective date | 2026-12-01 |
| Next scheduled review | 2027-12-01 |
| Framework | EU General Data Protection Regulation (Regulation (EU) 2016/679) |
| Template | `vendor-management` v2026.1 |

This policy sets how Brightpath Cloud (sample) selects, contracts with, monitors and offboards vendors that access its data or systems or support critical services, in proportion to the risk each one presents.

## 1. Purpose

Suppliers extend the attack surface of Brightpath Cloud (sample) and often hold its most sensitive data. This policy makes sure vendor risk is understood before a contract is signed, written into the contract, monitored for the life of the relationship and closed out cleanly at the end.

## 2. Scope

This policy applies to every third party that stores, processes or can access Brightpath Cloud (sample) data, connects to its networks or systems, or provides a service whose failure would disrupt operations, including SaaS and cloud providers, subprocessors, contractors, consultants and open-source support providers. Purely transactional purchases with no data or system access are out of scope.

## 3. Roles and responsibilities

| Role | Responsibilities |
|---|---|
| Policy owner (Chief Information Security Officer) | Owns the vendor risk methodology, approves high-risk vendors and exceptions, and reports vendor risk to the Executive Risk Committee. |
| Business owner | Sponsors the vendor, states the data and access involved, owns the relationship and ensures reassessments happen on time. |
| Security and privacy reviewers | Perform due diligence, assign the risk tier, define required contractual safeguards and track remediation. |
| Procurement and legal | Ensure no contract is signed before the review is complete and that required security and data protection terms are included. |

## 4. Policy requirements

Requirements use **must** for mandatory statements. Control references point to GDPR.

### 4.1 Inventory and risk tiering

- **VM-1.1** Brightpath Cloud (sample) must keep a vendor inventory recording each in-scope vendor, its business owner, the services provided, the data types and systems accessed, and the hosting locations. *(GDPR: Art. 30(1))*
- **VM-1.2** Each vendor must be assigned a risk tier (critical, high, moderate or low) based on data sensitivity, level of access, operational dependency and concentration risk.

### 4.2 Due diligence before onboarding

- **VM-2.1** Security and privacy due diligence proportionate to the risk tier must be completed and approved before a contract is signed or data is shared. Evidence may include independent assurance reports, certifications, questionnaires and penetration test summaries. *(GDPR: Art. 28(1))*
- **VM-2.2** Critical and high-risk vendors must be approved by the Chief Information Security Officer. Identified gaps must be remediated before go-live or accepted through the exception process.
- **VM-2.3** Cloud services must be assessed for shared-responsibility boundaries, configuration options, data residency and exit options before adoption.

### 4.3 Contractual safeguards

- **VM-3.1** Contracts must define security obligations appropriate to the risk tier, including confidentiality, access restrictions, encryption, vulnerability management, right to assess, and subcontractor flow-down. *(GDPR: Art. 28(3))*
- **VM-3.2** Vendors must be contractually required to notify Brightpath Cloud (sample) of security incidents affecting its data or services within 24 hours of discovery and to cooperate with the response. *(GDPR: Art. 28(3), Art. 33(2))*
- **VM-3.3** Vendors processing personal data on behalf of Brightpath Cloud (sample) must sign a data processing agreement that covers documented instructions, confidentiality of personnel, security measures, sub-processor approval, assistance with data subject rights, deletion or return at the end of service, and audit rights. *(GDPR: Art. 28(3), Art. 28(2))*
- **VM-3.4** Transfers of personal data outside the EEA through a vendor must rely on an adequacy decision or an approved transfer mechanism, supported by a documented transfer risk assessment. *(GDPR: Art. 44, Art. 46)*

### 4.4 Ongoing monitoring

- **VM-4.1** Critical and high-risk vendors must be reassessed annually and moderate-risk vendors every two years, and whenever the service, data or vendor ownership changes materially. *(GDPR: Art. 28(3))*
- **VM-4.2** Vendor incidents, assurance-report exceptions and service-level failures must be tracked to resolution, and material issues must be escalated to the Chief Information Security Officer.
- **VM-4.3** Critical vendors must have documented contingency or exit plans so that their failure does not cause an unacceptable disruption.

### 4.5 Offboarding

- **VM-5.1** At the end of a relationship, vendor access must be revoked, credentials rotated, and data returned or destroyed with written confirmation. *(GDPR: Art. 28(3))*

## 5. Framework alignment

Vendors that process personal data for you are processors and need an Article 28 contract. Map each vendor to your records of processing and to any international transfers.

| Control | Description | Addressed by |
|---|---|---|
| Art. 28(1) | Use only processors that give sufficient guarantees | VM-2.1 |
| Art. 28(2) | Processors engage sub-processors only with controller authorization | VM-3.3 |
| Art. 28(3) | Processor contracts must set out required terms | VM-3.1, VM-3.2, VM-3.3, VM-4.1, VM-5.1 |
| Art. 30(1) | Records of processing activities | VM-1.1 |
| Art. 33(2) | Processors notify controllers of breaches without undue delay | VM-3.2 |
| Art. 44 | General principle for international transfers | VM-3.4 |
| Art. 46 | Transfers subject to appropriate safeguards | VM-3.4 |

*References are to articles of Regulation (EU) 2016/679. Descriptions are short PolicyForge summaries, not legal text. GDPR obligations depend on your role (controller or processor) and facts; confirm the applicable requirements with qualified data protection counsel.*

## 6. Exceptions

A vendor may be onboarded before due diligence is complete only with a documented, time-bound exception approved by the Chief Information Security Officer that limits data and access until the review is finished.

## 7. Enforcement

Contracts signed or data shared outside this policy must be reported to the Chief Information Security Officer and reviewed retroactively. Repeated non-compliance by a business owner is escalated to the Executive Risk Committee.

## 8. Review and maintenance

The policy owner reviews this policy at least every 12 months (next review: 2027-12-01) and also when any of the following occurs:

- A significant incident at a vendor that affects Brightpath Cloud (sample).
- New regulatory or contractual requirements concerning suppliers or data transfers.
- A material change in the vendor portfolio, such as adopting a new critical cloud platform.

## 9. Definitions

| Term | Definition |
|---|---|
| Vendor | Any third party that provides goods or services to the organization, including subprocessors and contractors. |
| Critical vendor | A vendor whose failure or compromise would materially disrupt operations or expose highly sensitive data. |
| Subprocessor | A third party engaged by a vendor to process the organization's data. |

## 10. Related documents

- Access Control Policy
- Incident Response Policy
- Business Continuity Policy
- Data Processing Agreement Template

## Approval and revision history

| Version | Date | Author | Approved by | Summary of changes |
|---|---|---|---|---|
| 1.0 | 2026-12-01 | Chief Information Security Officer | Executive Risk Committee | Initial issue from template `vendor-management` v2026.1 |
