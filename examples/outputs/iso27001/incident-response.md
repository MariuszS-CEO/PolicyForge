# Incident Response Policy

**Brightpath Cloud (sample)** · ISO/IEC 27001:2022 · Policy version 1.0

> **Template notice.** This document is a policy template produced with PolicyForge. It is not legal advice, not a certification or attestation, and not a substitute for qualified counsel or an auditor. Review and adapt every statement to your organization, systems and obligations before approval.

## Document control

| Field | Value |
|---|---|
| Document ID | BPC-POL-IR |
| Policy owner | Chief Information Security Officer |
| Approved by | Executive Risk Committee |
| Classification | Internal |
| Effective date | 2026-12-01 |
| Next scheduled review | 2027-12-01 |
| Framework | ISO/IEC 27001:2022 (Annex A controls) |
| Template | `incident-response` v2026.1 |

This policy defines how Brightpath Cloud (sample) prepares for, detects, triages, contains, recovers from and learns from security incidents, including incidents involving personal data.

## 1. Purpose

A fast, coordinated response limits the impact of security incidents on customers, data and operations. This policy gives Brightpath Cloud (sample) a single severity model, clear decision rights and the notification discipline that contracts and regulations expect.

## 2. Scope

This policy covers any actual or suspected event that compromises the confidentiality, integrity or availability of Brightpath Cloud (sample) information or systems, including those operated by suppliers on its behalf. It applies to all workforce members and to third parties with incident-reporting obligations under contract.

## 3. Roles and responsibilities

| Role | Responsibilities |
|---|---|
| Policy owner (Chief Information Security Officer) | Owns the response plan, declares SEV-1 incidents, decides on external notification with legal counsel, and briefs the Executive Risk Committee. |
| Incident commander | Leads an individual incident: sets priorities, assigns tasks, keeps the timeline and decides when to escalate or close. |
| Security operations | Monitors alerts, performs triage and investigation, collects evidence and executes containment. |
| Legal, privacy and communications | Assess notification duties, prepare regulator, customer and public communications, and preserve privilege where appropriate. |
| All workforce members | Report suspected incidents immediately through the security incident channel or security@ mailbox and preserve, not destroy, potential evidence. |

## 4. Policy requirements

Requirements use **must** for mandatory statements. Control references point to ISO 27001.

### 4.1 Preparation

- **IR-1.1** Brightpath Cloud (sample) must maintain a documented incident response plan with playbooks for its most likely incident types, including credential compromise, ransomware, data exposure and supplier compromise. *(ISO 27001: A.5.24)*
- **IR-1.2** Named primary and backup responders, with current contact details for internal teams, counsel, insurers and key suppliers, must be maintained and verified each quarter. *(ISO 27001: A.5.24, A.5.2)*
- **IR-1.3** The plan must be exercised at least twice a year, including at least one scenario per year that involves executive decision-making, and improvements must be tracked to completion. *(ISO 27001: A.5.24, A.5.27)*

### 4.2 Detection and reporting

- **IR-2.1** Security-relevant logs from identity, endpoint, network, cloud and critical applications must be centrally collected and monitored for anomalies. *(ISO 27001: A.8.15, A.8.16)*
- **IR-2.2** Anyone who suspects an incident must report it without delay through the security incident channel or security@ mailbox. Good-faith reports must never lead to retaliation. *(ISO 27001: A.6.8)*

### 4.3 Triage and severity

- **IR-3.1** Each reported event must be triaged, recorded in the incident tracker, and classified as SEV-1 (critical), SEV-2 (high), SEV-3 (moderate) or SEV-4 (low) using the severity matrix in the response plan. *(ISO 27001: A.5.25)*
- **IR-3.2** An incident commander must be engaged within 30 minutes for SEV-1 incidents and within 4 hours for SEV-2 incidents, at any time of day. *(ISO 27001: A.5.26)*

### 4.4 Containment, eradication and recovery

- **IR-4.1** Responders must contain the incident to prevent further harm, eradicate the root cause, and restore affected services from known-good sources before declaring recovery. *(ISO 27001: A.5.26)*
- **IR-4.2** Evidence must be collected and preserved with a documented chain of custody whenever an incident may lead to legal, regulatory or disciplinary action. *(ISO 27001: A.5.28)*

### 4.5 Communication and notification

- **IR-5.1** Status updates must be shared with leadership and affected internal teams at a cadence set by the incident commander, at least every four hours during an active SEV-1. *(ISO 27001: A.5.26)*
- **IR-5.2** Customer, regulator, insurer and law-enforcement notifications must be decided by the Chief Information Security Officer with legal counsel and issued within contractual and statutory deadlines. *(ISO 27001: A.5.26, A.5.31)*

### 4.6 Post-incident review

- **IR-6.1** A blameless post-incident review must be completed within 10 business days of closing any SEV-1 or SEV-2 incident, covering timeline, root cause, impact and corrective actions with owners and due dates. *(ISO 27001: A.5.27)*
- **IR-6.2** Incident metrics, including counts by severity, time to detect and time to contain, must be reported to the Executive Risk Committee at least quarterly. *(ISO 27001: A.5.27)*

## 5. Framework alignment

Clause 10 corrective action and Annex A incident controls work together: record every incident, its classification and the corrective actions that follow, and show that lessons learned feed back into the ISMS.

| Control | Description | Addressed by |
|---|---|---|
| A.5.2 | Security roles and responsibilities are assigned | IR-1.2 |
| A.5.24 | Incident management is planned and prepared | IR-1.1, IR-1.2, IR-1.3 |
| A.5.25 | Security events are assessed and classified | IR-3.1 |
| A.5.26 | Incidents are responded to under documented procedures | IR-3.2, IR-4.1, IR-5.1, IR-5.2 |
| A.5.27 | Lessons from incidents strengthen controls | IR-1.3, IR-6.1, IR-6.2 |
| A.5.28 | Evidence related to events is identified, collected and preserved | IR-4.2 |
| A.5.31 | Legal, regulatory and contractual requirements are identified | IR-5.2 |
| A.6.8 | Personnel can report observed or suspected security events | IR-2.2 |
| A.8.15 | Activity logs are produced, protected and analysed | IR-2.1 |
| A.8.16 | Networks, systems and applications are monitored for anomalies | IR-2.1 |

*Control identifiers refer to ISO/IEC 27001:2022 Annex A. Descriptions are short PolicyForge paraphrases, not the standard's text; consult the licensed standard and ISO/IEC 27002 for authoritative wording and guidance.*

## 6. Exceptions

The incident commander may deviate from this policy during an active incident when following it would increase harm, provided the deviation and its rationale are recorded in the incident timeline and reviewed in the post-incident review. Standing exceptions require approval by the Chief Information Security Officer.

## 7. Enforcement

Failure to report a known incident, or concealment or destruction of evidence, is a serious breach of this policy and may lead to disciplinary action. Suppliers that fail to meet contractual incident-reporting obligations are handled under the Vendor Management Policy.

## 8. Review and maintenance

The policy owner reviews this policy at least every 12 months (next review: 2027-12-01) and also when any of the following occurs:

- Every SEV-1 incident and any exercise that reveals a material gap.
- Changes to notification laws or customer contractual commitments.
- Significant changes to the technology stack, monitoring tools or response partners.

## 9. Definitions

| Term | Definition |
|---|---|
| Security event | An observable occurrence that may indicate a security issue but has not yet been confirmed as harmful. |
| Security incident | A confirmed or reasonably suspected event that compromises the confidentiality, integrity or availability of information or systems. |
| Personal data breach | A security incident leading to accidental or unlawful destruction, loss, alteration, unauthorized disclosure of, or access to, personal data. |

## 10. Related documents

- Business Continuity Policy
- Access Control Policy
- Vendor Management Policy
- Incident Response Plan and Playbooks

## Approval and revision history

| Version | Date | Author | Approved by | Summary of changes |
|---|---|---|---|---|
| 1.0 | 2026-12-01 | Chief Information Security Officer | Executive Risk Committee | Initial issue from template `incident-response` v2026.1 |
