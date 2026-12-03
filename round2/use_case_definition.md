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

## 3. Proposed AI solution and system type

**Proactive AI-Powered Procurement Exception Management and Supplier Risk Assistant**

A human-in-the-loop decision-support system combining deterministic Python calculations with generative AI explanations and recommendations.

The proposed application will:

- Automatically identify and display up to ten critical purchase orders.
- Rank orders with positive modelled stockout exposure using stockout days × daily demand, with a deterministic PO ID tie-breaker. This score represents potential units of demand exposed, not confirmed lost sales.
- Allow managers to select an order and generate a report with one click, without typing a PO number or prompt.
- Provide historical supplier order counts, late delivery rates, average delays and modelled stockout exposure. Exclude the selected order and later or not-yet-received orders from historical context when simulating an as-of date; disclose insufficient history where applicable.
- Use predefined prompts and structured output validation to generate evidence-based explanations and proportionate recommendations.
- Retain human responsibility for procurement decisions.

### Proposed exception rules

| Severity | Deterministic rule | Management action |
|---|---|---|
| High | Calculated stockout days > 0 | Prioritise investigation |
| Medium | Delay days > 0 and stockout days = 0 | Monitor and investigate as appropriate |
| Low | No delivery delay and no stockout exposure | Routine monitoring |

The default critical list includes High cases only. Medium cases remain accessible through filtering rather than appearing as critical alerts. Additional thresholds require business validation. Invalid or inconsistent data must be flagged rather than silently classified.

### Technology

Python/Pandas for deterministic business logic; LangGraph for AI workflow orchestration; Streamlit for the management interface; OpenAI LLM for explanations and recommendations; LangSmith for monitoring and evaluation; Tableau for management reporting.

The existing Round 1 n8n POC remains unchanged and serves as the foundation for the MVP.

The MVP simulates proactive exception management using historical records. It does not predict future delays or establish current inventory availability.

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

| KPI | Proposed target | Validation method |
|---|---|---|
| Deterministic severity and numerical accuracy | 100% agreement with independently checked reference calculations | Fresh test cases, including boundary and invalid-input cases |
| Critical-order ranking | 100% agreement with independently calculated ranking rules | Compare displayed list against reference ranking |
| Recommendation quality | At least 90% of reviewed reports meet a predefined relevance, grounding and actionability rubric | Human review of fresh cases |
| Unsupported factual claims | Zero in the reviewed test sample | Compare report claims against supplied evidence |
| Report generation latency | Median ≤15 seconds in the MVP test environment | LangSmith/application timing |
| Investigation time | At least five minutes net time saved per report | Timed comparison with existing process during pilot |
| Usability | Managers can select a critical order and generate a report without entering an ID or prompt | End-to-end usability test |

Targets are proposed acceptance criteria, not achieved results. The five-minute saving and anticipated usage must be validated before financial benefits are treated as credible.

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

The solution evolves from reactive single-order analysis to proactive prioritisation, one-click reporting and historical supplier context. The procurement interview is pending and will inform thresholds, operational assumptions, adoption scenarios and the business case.
