# GDPR Documentation — Proactive Procurement Risk and Mitigation Assistant

## 1. Scope and responsibilities

The MVP uses a public synthetic procurement dataset (840 historical orders) and 30 simulated open orders. No real supplier contacts, employee records or confidential OBI data are intentionally included. Synthetic business records are not personal data merely because they contain fictional supplier names. Account identifiers, service telemetry and user-entered information may nevertheless constitute personal data. The MVP is not a certification of GDPR compliance.

For production, the fictional retailer would normally be the controller for procurement processing; hosting, model and monitoring providers may act as processors where they process data on its instructions. Confirm roles, contracts and any independent controller activities before deployment. The retailer's DPO/privacy team advises and monitors; procurement and IT own implementation.

## 2. Data flow map

```mermaid
flowchart TD
 A[Historical synthetic CSV and simulated open orders] --> B[Python risk calculation and supplier history]
 B --> C[Streamlit user selection]
 C --> D[LangGraph evidence validation]
 D --> E[OpenAI model: selected evidence]
 E --> F[Python report metric validation]
 F --> G[Streamlit report and PDF or Markdown export]
 D -. tracing .-> H[LangSmith EU project]
 E -. tracing .-> H
 F -. tracing .-> H
 G --> I[Human procurement review]
```

Production would replace CSV ingestion with a read-only ERP integration and an access-controlled application. Minimise fields before model calls and tracing; exclude contact details, employee identifiers, credentials and free-text notes unless strictly necessary. Reports are not automatically emailed and purchasing decisions are not executed. The current public deployment is not yet implemented.

## 3. Proposed processing register (Article 30)

| Processing / purpose | Data and subjects | Proposed legal basis | Recipients | Proposed retention |
|---|---|---|---|---|
| Procurement exception analysis | PO details; supplier contact or sole-trader identifiers only if necessary | Art. 6(1)(f), legitimate interests in supply continuity, subject to balancing test | Authorised procurement staff; approved processors | Derived reports 90 days; source ERP records follow approved statutory and business schedules |
| Supplier communication | Business contact names and addresses; draft messages | Art. 6(1)(f); Art. 6(1)(b) only where necessary for a contract with the individual concerned | Procurement staff and intended supplier after approval | Approved correspondence per records policy; unused drafts 30 days |
| Access and security | Employee account IDs, authentication and security events | Art. 6(1)(f), subject to balancing and applicable employment law | Authorised IT/security and hosting provider | 90 days, longer only for justified incidents |
| AI monitoring and quality assurance | Minimised prompts, outputs, run IDs and technical metadata; incidental identifiers possible | Art. 6(1)(f), subject to necessity and balancing | Restricted AI operations team and approved monitoring/model processors | 30 days for identifiable traces; aggregate anonymised metrics longer where justified |

These periods and legal bases are proposals, not verified vendor settings or final legal determinations. No special-category data is required. Do not use employee monitoring data for performance scoring. Maintain the full register, controller contacts, transfer details and security measures before pilot. Apply applicable German employment privacy and co-determination requirements where relevant.

## 4. Short DPIA (Articles 35–36)

**Highest-risk scenario:** live ERP evidence or free-text input containing personal data is transmitted to an external model and retained in monitoring traces or downloadable reports. Unauthorised access or inaccurate generated statements could harm employees or supplier contacts.

**Necessity and proportionality:** procurement risk can normally be assessed using order IDs, product data, delivery dates and aggregate supplier statistics. Personal contact information is unnecessary for model analysis; insert approved contact details locally after human review if needed. No automated individual scoring or solely automated decisions with legal or similarly significant effects are intended (Article 22).

Scale: likelihood (L) and impact (I), 1–5; score = L × I. Residual scores assume controls are implemented and tested.

| Risk | Initial L×I | Proposed controls | Residual L×I |
|---|---:|---|---:|
| Personal data exposed through model prompts or traces | 4×4=16 | Field allowlist, redaction, restricted tracing, retention limits, processor agreements | 2×4=8 |
| Unauthorised access or report disclosure | 4×4=16 | SSO/RBAC, TLS, encryption, access logging, controlled exports | 2×4=8 |
| Inaccurate statements about identifiable contacts | 3×4=12 | Evidence checks, human approval, correction procedure, no automatic sending | 2×3=6 |
| Unlawful international transfers | 3×4=12 | Verify processing locations, transfer mechanism and safeguards | 1×4=4 |
| Excessive retention or secondary employee monitoring | 3×4=12 | Purpose restriction, deletion schedules, access audits, no performance scoring | 1×4=4 |

The synthetic MVP does not by itself establish a mandatory DPIA trigger. Conduct formal screening before production; complete a full DPIA if processing is likely to result in high risk. Consult the DPO and, where required, employee representatives. If high residual risk remains despite mitigation, consult the supervisory authority under Article 36 before processing. Scores are illustrative planning judgments, not measured risks.

## 5. Data subject rights

Provide Articles 13–14 notices explaining purposes, bases, recipients, retention, transfers and rights. Route requests to the controller's privacy team; verify identity proportionately and respond normally within one month (Article 12), with lawful extensions where applicable. Support access, rectification, erasure, restriction, objection and portability where applicable. Search ERP records, reports and identifiable traces; propagate corrections/deletions to processors as required, subject to lawful retention exceptions. Inform individuals of complaint rights. Do not promise portability for all legitimate-interest processing.

## 6. Third parties and international transfers

| Service | Current / proposed role | Required verification |
|---|---|---|
| OpenAI API | Current model inference | Article 28 agreement where applicable; retention, training use, subprocessors, processing locations and transfer safeguards |
| LangSmith | Current monitoring, EU endpoint configured | Verify contractual region, support access, subprocessors, retention and deletion; EU endpoint alone does not establish compliance |
| Cloud hosting (e.g. Render) | Proposed, not deployed | Select approved region, review DPA, access, subprocessors, backup and transfer arrangements |
| ERP / identity provider | Proposed production integration | Read-only access, least privilege, contractual roles and data minimisation |

For transfers outside the EEA, verify an applicable adequacy decision (including relevant certification where relied on) or Article 46 safeguards such as SCCs, with transfer impact assessment and supplementary measures where necessary. Do not assume any provider is approved solely because it offers an EU region. Verify current contractual terms before live data is introduced.

## 7. Technical and organisational measures

Current MVP: synthetic inputs, environment-variable credentials, deterministic risk calculations, six mandatory output metric checks, human review warnings, no autonomous purchasing. Six regression cases passed metric checks; qualitative errors remain. These controls are not comprehensive privacy or security validation.

Before production: implement privacy by design/default (Art. 25), access control, secrets management, encryption, redaction, retention/deletion testing, incident response, processor due diligence and periodic security testing (Art. 32). Notify the supervisory authority within 72 hours of awareness where Article 33 requires it; notify affected individuals without undue delay where Article 34 requires it. Restrict public demos to synthetic data and protect API usage.

## 8. Pilot release gate

Privacy owner/DPO reviews legal bases, notices, DPIA screening and contracts; IT/security verifies access, transfers, redaction and deletion; procurement confirms human review and purpose limitation. No live personal data until outstanding controls are approved. Reassess on material changes to data, model, deployment or intended purpose.

## Legal references

- Regulation (EU) 2016/679, particularly Articles 5, 6, 12–22, 25, 28, 30, 32–36 and 44–49: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- EDPB guidance and recommendations: https://www.edpb.europa.eu/our-work-tools/general-guidance_en

This is a capstone planning assessment, not legal advice or a completed production compliance audit.
