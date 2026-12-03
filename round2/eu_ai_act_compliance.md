# EU AI Act Compliance Assessment

**System:** Proactive Procurement Risk and Mitigation Assistant  
**Assessment date:** 3 December 2026 | **Status:** Preliminary educational assessment; production approval pending.

## 1. Intended purpose and scope

The assistant supports procurement specialists in a fictional large DIY retailer. Python calculates exception severity and stockout exposure; LangGraph orchestrates evidence validation, GPT-4o-mini report generation and deterministic output checks. Streamlit presents results and downloadable management reports. LangSmith records execution evidence. The MVP uses synthetic historical procurement records and simulated open orders, not live ERP transactions. It does not place orders, send emails, select suppliers autonomously or evaluate employees.

## 2. Risk classification

| Assessment step | Conclusion |
|---|---|
| Article 3: AI system | The LLM-based recommendation component qualifies as AI; deterministic calculations alone are conventional software. |
| Article 2: scope | Classroom development may fall within the pre-market development exclusion. Assess production deployment separately; real-world testing is not automatically excluded. |
| Article 5: prohibited practices | No prohibited practice identified in the intended commercial use. No manipulation, social scoring of individuals or biometric processing. |
| Article 6(1), Annex I | Not a regulated product or safety component in its intended use. |
| Article 6(2), Annex III | Ordinary commercial supplier and inventory decision support is outside the listed high-risk use cases. No employment assessment, essential-service eligibility or critical-infrastructure safety management. |
| Article 50 | Assess transparency duties for direct human interaction and generated text. |

**Conclusion:** Non-high-risk AI with applicable transparency obligations. This conclusion is based on intended purpose, not merely the presence of human oversight. Commercial and operational risks remain significant. Reassess if the system is extended to worker evaluation, individual creditworthiness, safety-critical infrastructure or another regulated purpose.

## 3. Obligations and controls

| Provision | Application and evidence | Status / next action |
|---|---|---|
| Article 4: AI literacy | Train buyers to interpret synthetic estimates, evidence limitations, warnings and recommendations. | Training and attendance records planned before pilot. |
| Article 5 | Restrict intended purpose; prohibit individual scoring and deceptive use. | Scope documented; formal acceptable-use policy pending. |
| Article 50(1), (5) | Inform users clearly that reports are AI-generated, at or before first interaction. | AI assistant and report labels present in concept; verify explicit disclosure in UI and accessibility before release. |
| Article 50(2) | Assess machine-readable marking and detectability of generated text, including PDF and Markdown exports. Do not assume the standard editing exception applies to generated recommendations. | Human-readable disclosure is not sufficient proof; technical marking and upstream capabilities require verification. |
| Article 50(4) | Internal procurement reports are not intended to inform the public on matters of public interest. | Reassess if publication purpose changes. |
| GDPR | Separate assessment for production contact details, account identifiers and logs. | See GDPR documentation; vendor and transfer checks pending. |

The future solution integrator is the likely downstream system provider; the retailer is the deployer (and may also be provider if it puts its own system into service under its name). The upstream model provider retains its applicable model-level obligations. Confirm roles contractually before deployment.

## 4. Conformity assessment summary

### Applicability

Formal high-risk conformity assessment under Article 43, high-risk CE marking under Article 48 and high-risk registration under Article 49 are not triggered by the assessed intended purpose. The Article 6(3) exception for certain Annex III systems is not relied upon. The following internal readiness review is voluntary governance, not a statutory conformity certificate or declaration.

### Evidence and verification

| Control | Current MVP evidence | Production readiness gap |
|---|---|---|
| Data governance | Public synthetic historical dataset; 30 simulated open orders; documented provenance. | Validate real ERP data quality, access, freshness and representative coverage. |
| Accuracy | Six regression cases, 36/36 labelled metric checks passed. | Independent unseen-case testing, units and alternative-supplier checks. |
| Traceability | LangSmith baseline and V2 traces; CSV/JSON evaluation evidence. | Define retention, access, version tracking and incident procedures. |
| Human oversight | Reports recommend human review; no autonomous execution. | Enforce approval workflow and train users to reject unsupported recommendations. |
| Robustness | Evidence checks, invalid-order handling and report warnings. | Test outages, malformed inputs, prompt injection, access controls and failure recovery. |
| Transparency | Synthetic data limitations and AI-generated recommendations documented. | Verify user disclosures and generated-text marking. |

Regression evaluation achieved six successful executions with average latency 9.81 seconds. This is not a comprehensive factual-accuracy result: residual errors include incompatible unit comparisons, incorrect alternative lead times and coverage interpretations, and inconsistent approval wording. The baseline and improved evaluations are AI-assisted desk reviews, not independent expert certification.

### Release decision and responsibilities

- Procurement owner: confirm useful, proportionate mitigation and retain decision authority.
- Technical owner: verify reproducibility, security, deterministic metrics and failure handling.
- Compliance/privacy owner: confirm classification, transparency, vendor contracts and data protection.
- Pilot sponsor: approve restricted pilot only after outstanding controls are addressed.

Proposed gates: all mandatory metrics correct; no unsupported critical factual claims in an independently reviewed representative test set; no unauthorised actions; user training completed; documented incident escalation and rollback. Pause use on material errors or data exposure. Review after model, prompt, data or intended-purpose changes. Production approval has not been granted.

## 5. Technical documentation outline

The following voluntary technical file draws on the structure of Annex IV without claiming that high-risk documentation duties apply.

1. System identification, version, intended purpose, users and exclusions — `use_case_definition.md`.
2. Architecture, components, dependencies and execution — `mvp_documentation.md`, `mvp/`, root `requirements.txt` and `.env.example`.
3. Data provenance, preparation and simulation — `../round1/data/`, `mvp/generate_open_orders.py`, `mvp/open_purchase_orders.csv`.
4. Model and prompt configuration, deterministic business rules and validation — `mvp/proactive_workflow.py`, `mvp/procurement_logic.py`.
5. Testing, monitoring and known limitations — `langsmith/proactive_evaluation_baseline.md`, `langsmith/proactive_evaluation_review.md`, evaluation CSV/JSON and trace evidence.
6. Risk controls, ownership and residual risks — `roi_risk_assessment.md`.
7. Privacy, security, data flow and supplier agreements — `gdpr_documentation.md` (separate deliverable).
8. Deployment, training, change control and post-deployment monitoring — `strategic_plan.md` (separate deliverable).

Before release, record exact model/version, code commit, approved configurations, test results, sign-offs and change history. Never include API secrets in the public repository.

## 6. Legal references

- [Regulation (EU) 2024/1689, current consolidated text on EUR-Lex](https://eur-lex.europa.eu/eli/reg/2024/1689) (consolidation dated 27 July 2026): Articles 2–6, 43, 48–50, Annexes I, III and IV.
- [Original Official Journal text](https://eur-lex.europa.eu/eli/reg/2024/1689/oj).

This assessment is for the capstone and is not legal certification. Verify the applicable consolidated legislation, implementation dates and guidance again before real-world deployment.
