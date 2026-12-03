# Procurement Expert Validation

## 1. Purpose and methodology

A written questionnaire was completed by one procurement practitioner with reported experience in DIY retail and Microsoft Dynamics 365 Finance & Operations (D365 F&O). The objective was to validate the proposed procurement exception management assistant, operational requirements and potential business value.

The findings are anonymised, self-reported practitioner input, not independently verified company facts or measured pilot results. The project remains a fictional large DIY retailer using synthetic data.

## 2. Current procurement challenges

- Manual investigation of delayed orders, missing confirmations, shipping notice discrepancies and planning exceptions.
- Fragmented information across purchase orders, inventory coverage, supplier scorecards and promotional plans.
- Difficulty linking delayed purchase orders to shelf-availability risks.
- Additional effort coordinating suppliers, warehouses and replenishment teams.

The respondent considered an automatically prioritised daily top-10 critical purchase order list extremely useful for reducing exception noise.

## 3. Workload and business value

| Indicator | Practitioner estimate |
|---|---|
| Active PO lines per buying desk per month | 1,500–3,000+ |
| Lines requiring manual intervention | 10–15% |
| Investigation time per exception | 15–25 minutes |
| Potential time saved per exception | 10–15 minutes |
| Specialists per procurement/replenishment unit | 5–12 |

These estimates inform the Round 2 ROI scenarios. The number of participating desks, adoption rate, eligible exception volume and realised net time savings remain planning assumptions requiring pilot validation. The synthetic dataset contains purchase orders rather than a verified production PO-line workload. Reclaimed staff time represents capacity value, not guaranteed cash savings.

## 4. Implications for MVP design

| Practitioner requirement | Design decision |
|---|---|
| Automatically prioritise critical orders | Retain top-10 ranking using modelled stockout days × daily demand |
| Explainable prioritisation | Retain deterministic Python severity and priority calculations |
| Supplier reliability at order level | Retain historical delivery metrics; add trailing 90-day delivery performance where sufficient records exist |
| Consolidated risk briefing | Generate evidence-based explanations and proportionate recommended actions |
| Vendor communication | Add a draft supplier email for human review, without automatic sending |
| Promotional and seasonal demand | Future enhancement requiring additional data |
| Store coverage and network impact | Future enhancement requiring live inventory and store-level data |
| OTIF and replacement options | Future enhancement requiring received quantities and alternative supply information |

The current MVP is a retrospective simulation. Its stockout exposure is modelled, not an observed shortage or live forecast. Supplier history must use only receipts preceding the selected analysis cutoff. On-time delivery rate must not be presented as OTIF. Root causes, actual lost margin and inventory availability must not be invented by the LLM.

## 5. Adoption risks and controls

| Concern identified | Proposed control |
|---|---|
| Inaccurate master data and forecasts | Input validation, data quality checks and pilot calibration |
| Alert fatigue | Prioritise material exposure rather than all delayed orders |
| Integration and confidentiality | Synthetic data for MVP; read-only access, security review and access controls before ERP integration |
| Explainability and trust | Display source metrics, ranking rules and limitations alongside AI recommendations |
| Incorrect or unsupported recommendations | Ground prompts in supplied evidence, evaluate outputs and require human review |

## 6. Proposed pilot success measures

- Net investigation time saved: initial conservative target of at least five minutes per eligible exception, compared with a measured manual baseline.
- Deterministic calculations: 100% agreement with independently checked business rules in the test sample.
- Recommendation quality: assess factual grounding, relevance, actionability and unsupported claims using representative cases.
- User acceptance: assess whether procurement users consider the ranked list and briefing useful for prioritisation.

For future live deployment, monitor on-shelf availability, promotional fulfilment, emergency freight expenditure and staff hours reclaimed. The respondent suggested a 0.5–1% improvement in on-shelf availability as potentially meaningful; this is not an established project outcome or forecast.

## 7. Conclusion and limitations

The questionnaire supports retaining the Round 1 use case and evolving it from reactive single-order analysis into proactive exception prioritisation and decision support. The practitioner estimates provide a basis for scenario modelling, not proof of realised ROI. One respondent cannot establish representative industry-wide findings. No live ERP integration, production inventory validation or measured operational time savings have been demonstrated.

**Evidence source:** Written procurement practitioner questionnaire, received 1 December 2026. Identifying and company-specific internal details are omitted from this public-project summary.
