# Procurement Performance & Supplier Risk Dashboard

## Purpose
Support procurement managers in identifying delivery exceptions, supplier performance issues and potential stockout exposure for a fictional large DIY retailer inspired by OBI. The dashboard combines procurement performance indicators with AI decision-support insights and recommended management actions.

## Access
[Published Tableau Public dashboard](https://public.tableau.com/app/profile/martha.olukayode/viz/ProcurementPerformanceSupplierRiskDashboard/ProcurementRiskDashboard)

The top two rows contain seven KPIs, followed by supplier comparisons, a monthly delivery trend and an AI Insights & Recommended Actions section. Hover over chart marks to inspect values.

## Data source
- [Supply Chain Dataset — Purchase Orders, Lead Times and Stockouts](https://databasesample.com/datasets/supply-chain-dataset-purchase-orders-lead-times-and-stockouts)
- Prepared source: `round1/data/processed/procurement_analysis.csv`.
- Synthetic historical data: 840 purchase orders, 12 suppliers, 2025. Not actual OBI operational data.
- Tableau extract: 840 rows and 33 fields.

## KPI definitions and rationale

| KPI | Result | Definition and business relevance |
|---|---:|---|
| Total Purchase Orders | 840 | Distinct purchase order IDs; establishes transaction volume. |
| Total Procurement Value | 15.42M | Sum of order value; indicates purchasing exposure. Currency unspecified. |
| Delayed Orders | 672 | Distinct orders flagged as delayed; quantifies exceptions. |
| Late Delivery Rate | 80% | Delayed orders / total orders; measures delivery reliability. |
| On-Time Delivery Rate | 20% | 1 minus late delivery rate; complements reliability assessment. |
| Stockout-Affected Orders | 260 | Distinct orders with calculated stockout exposure; identifies potentially affected transactions. |
| Total Stockout Days | 2,517 | Sum of calculated stockout days across orders; indicates cumulative exposure, not distinct calendar days. |

Rate calculations assume one record per purchase order in the prepared dataset.

## Visualisations and findings

- **Late Delivery Rate by Supplier:** Doyle Group has the highest observed rate (94.4%).
- **Stockout Days by Supplier:** Vandervort - Ankunding has the highest calculated total (617 days).
- **Monthly Delivery Performance:** March has the highest observed late delivery rate (93.0%).

These findings help procurement managers prioritise supplier investigations and provide context for the AI procurement exception assistant. They do not establish the causes of delays.

## AI Insights & Recommended Actions

Following Round 1 instructor feedback, the dashboard was enhanced to communicate the AI solution's preliminary results, recommended management actions and expected business value.

### POC evaluation results

| Metric | Result |
|---|---:|
| Evaluated purchase orders | 30 |
| Correct severity classifications | 29/30 |
| Severity accuracy | 96.67% |
| Median analysis time (P50) | 11.59 seconds |

The reported latency was measured during the Python-based LangSmith evaluation, not the end-to-end n8n workflow.

### Recommended management actions

| Exception severity | Recommended action |
|---|---|
| High | Prioritise orders with potential stockout exposure. |
| Medium | Investigate delivery delays and monitor supplier performance. |
| Low | Continue routine monitoring. |

### Expected business value

- Faster investigation of procurement exceptions.
- Consistent prioritisation of delivery risks.
- Reduced manual workload.
- Improved management decision support.

The AI Insights section presents static POC evaluation results and recommended actions rather than live AI-generated analysis. All procurement decisions remain subject to human review and approval.

## Round 2 Business Validation

An anonymised procurement practitioner interview was completed during Round 2 to assess:

- Existing procurement processes and operational challenges.
- Current approaches to delivery exceptions and supplier risk management.
- Reporting requirements and decision-making processes.
- Potential opportunities and barriers to AI adoption.

The findings informed the development of the proactive MVP, particularly:

- Automatic prioritisation of the Top 10 critical purchase orders.
- Stockout exposure and supplier performance assessment.
- Alternative supplier analysis and preventive mitigation recommendations.
- Graphical supplier performance reporting for management.
- Revised workload, time-saving and ROI assumptions.

The findings represent practitioner insights rather than independently verified company-wide operational data.

No confidential company information or personal data is included.

See [Round 2 Expert Validation](../../round2/expert_validation.md).

## Limitations

- Historical synthetic data cannot establish actual retailer performance, future delays, live inventory availability or realised losses.
- Stockout days are modelled from delivery delays and safety cover rather than independently observed inventory events.
- The expanded LangSmith evaluation achieved 96.67% severity accuracy across 30 held-out synthetic purchase orders. One classification error was identified and documented.
- The evaluation measures severity classification only, not overall report accuracy or production readiness.
- Expected business benefits require pilot validation.
- The dashboard provides descriptive decision support, while the AI workflow operates as a separate component.

Round 2 introduced deterministic severity classification, structured report validation and regression testing of the improved MVP. Further independent testing and pilot validation are required before production deployment.

See [Round 2 Evaluation Review](../../round2/langsmith/proactive_evaluation_review.md).

## Evidence and reproducibility

- Published Tableau Public dashboard: link provided above.
- Updated Tableau packaged workbook (.twbx): stored in `round1/dashboard/`.
- Dashboard screenshots: stored in `round1/dashboard/screenshots/`.
- Open the packaged workbook in Tableau to inspect worksheets and calculations. If prompted for the source CSV, reconnect to the prepared dataset.
- The updated published layout was visually verified by the project author.

### Procurement Performance and Supplier Risk

![Procurement Dashboard](screenshots/01_procurement_dashboard.png)

### Monthly Delivery Performance and AI Insights

![AI Insights and Recommended Actions](screenshots/02_ai_insights_dashboard.png)

