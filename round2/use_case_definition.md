# Use Case Definition — Round 2

## 1. Business problem

Procurement managers in large retail enterprises need to identify delivery exceptions, prioritise potential stockout exposure and assess supplier reliability without manually investigating every purchase order.

The Round 1 synthetic dataset contains 840 historical purchase orders, of which 672 (80%) were delayed and 260 had modelled stockout exposure. Treating every delay as a critical exception would create excessive workload. The existing POC also requires managers to know the purchase order ID and enter an analysis request before receiving recommendations.

These findings illustrate the problem in a simulated environment; they do not establish actual OBI performance. Business relevance and expected time savings remain subject to procurement expert and pilot validation.

## 2. Company profile

| Attribute | Description |
|---|---|
| Industry | DIY and home improvement retail |
| Size | Large enterprise |
| Reference | Fictional retailer inspired by OBI |
| Assumed current state | ERP-based purchasing, supplier records and management reporting, with manual exception investigation |
| Data | Synthetic historical procurement records: 840 orders, 12 suppliers and 30 items |

No specific ERP installation or internal OBI process is assumed to be verified.

## 3. AI solution and system type

**Proactive Procurement Risk and Mitigation Assistant**

A human-in-the-loop decision-support system combining deterministic Python calculations with generative AI explanations and recommendations.

The implemented MVP provides:

- Proactive monitoring of 30 simulated open purchase orders.
- Automatic identification and prioritisation of the Top 10 critical orders.
- Deterministic ranking using potential stockout days × daily demand, followed by delay duration and purchase order ID as tie-breakers.
- One-click AI report generation without entering a purchase order ID or prompt.
- Historical supplier performance analysis, including order counts, late delivery rates, average delays and preceding 90-day performance where available.
- Alternative supplier assessment, including indicative delivery lead times and evidence strength.
- AI-generated preventive mitigation recommendations and draft supplier communications.
- Automated validation of six required report metrics.
- Graphical supplier performance reporting and downloadable PDF management reports.
- Historical procurement performance analysis.

The priority score represents potential units of demand exposed, not confirmed lost sales.

### Implemented exception rules

| Severity | Deterministic rule | Management action |
|---|---|---|
| High | Potential stockout days > 0 | Prioritise investigation and preventive mitigation |
| Medium | Anticipated delay > 0 and potential stockout days = 0 | Monitor and investigate as appropriate |
| Low | No anticipated delay and no potential stockout exposure | Routine monitoring |

The default critical list includes High cases only. Medium and Low cases remain accessible through filtering.

Additional business thresholds and comprehensive invalid-input validation require further development before production deployment.

### Technology

Python/Pandas for deterministic business logic; LangGraph for AI workflow orchestration; GPT-4o-mini for explanations and recommendations; Streamlit for the management interface; LangSmith for monitoring and evaluation; Tableau, Plotly and Matplotlib for visualisation; ReportLab for PDF management reports.

The original Round 1 n8n POC is retained as the foundation for the MVP.

The proactive workspace uses synthetic open purchase orders derived from historical records. It does not predict future delays or establish current inventory availability.

All operational procurement decisions remain subject to human approval.

## 4. Stakeholders and interests

| Stakeholder | Interest and responsibility |
|---|---|
| CEO / executive sponsor | Business value, transparency and controlled investment |
| Procurement manager | Prioritised exceptions, reliable advice and approval of actions |
| Buyers / procurement specialists | Reduced investigation effort and usable reports |
| Supply chain / inventory teams | Visibility of potential stockout exposure |
| IT / ERP team | Reliable integration, data quality and maintainability |
| Data protection and security teams | Lawful processing, access controls and risk management |
| AI solution team | Implementation, evaluation, monitoring and documentation |

## 5. Measurable success criteria

| KPI | Target | Validation method |
|---|---|---|
| Deterministic severity and numerical accuracy | 100% | Independent reference calculations and boundary tests |
| Critical-order ranking | 100% agreement with ranking rules | Comparison against reference calculations |
| Recommendation quality | At least 90% actionable, relevant and grounded recommendations | Human review of fresh cases |
| Unsupported critical factual claims | Zero | Comparison against supplied evidence |
| Report generation latency | Median ≤15 seconds | LangSmith and application timing |
| Investigation time | At least 10 minutes net saving per assisted exception | Timed pilot comparison |
| User adoption | At least 80% of eligible cases | Pilot usage monitoring |
| Human oversight | 100% human approval before operational actions | Approval and audit records |

### MVP evaluation results

- Six deterministic business logic tests passed.
- Six V2 regression cases completed successfully.
- 36/36 required numerical and categorical validation checks passed.
- Average V2 execution time: 9.81 seconds.
- Qualitative evaluation identified remaining limitations requiring human oversight.

These results apply to the tested workflow version and do not establish complete narrative accuracy or production readiness. Subsequent minor prompt refinements were not subjected to the full regression evaluation.

The operational and financial targets remain subject to pilot validation.

See [MVP evaluation review](langsmith/proactive_evaluation_review.md) and [Strategic implementation plan](strategic_plan.md).

## 6. Out-of-scope boundaries

- Live ERP integration and production deployment.
- Real-time inventory monitoring or predictive delivery forecasting.
- Autonomous purchasing, supplier sanctions or ERP write-back.
- Processing confidential company information or real personal data in the prototype.
- Automatic financial loss estimates from modelled stockout exposure.
- Unrestricted natural-language chat and automated notifications.

## 7. Evolution from Round 1

Decision: **KEEP** the industry, company size and core use case.

Round 1 established a working n8n POC, Tableau dashboard and LangSmith evaluation. Following instructor feedback, the dashboard was enhanced with actionable insights and the evaluation expanded from three development cases to 30 previously untested synthetic orders. The expanded experiment achieved 29/30 correct severity classifications (96.67%), with median latency of 11.59 seconds in the separate Python evaluation harness.

PO147 was incorrectly classified as Low rather than Medium despite a one-day delay and zero modelled stockout days. Round 2 addresses this by moving severity classification into deterministic Python logic and evaluating the AI primarily on grounded explanations and recommendation quality.

The solution evolved from reactive single-order analysis into proactive risk prioritisation, one-click reporting, historical supplier intelligence, alternative supplier assessment and preventive mitigation recommendations.

The anonymised procurement practitioner interview was completed and informed the final MVP functionality, management reporting requirements, workload assumptions and revised business case.

The MVP was implemented, locally tested and demonstrated during the final capstone presentation.

Supporting evidence:

- [Expert validation](expert_validation.md)
- [MVP documentation](mvp_documentation.md)
- [MVP demonstration recording](mvp/evidence/mvp_demo.md)
- [ROI and risk assessment](roi_risk_assessment.md)
