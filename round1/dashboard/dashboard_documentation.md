# Procurement Performance & Supplier Risk Dashboard

## Purpose
Support procurement managers in identifying delivery exceptions, supplier performance issues and stockout exposure for a fictional large DIY retailer inspired by OBI.

## Access
[Published Tableau Public dashboard](https://public.tableau.com/app/profile/martha.olukayode/viz/ProcurementPerformanceSupplierRiskDashboard/ProcurementRiskDashboard)

Open the published link in a browser. The top two rows contain seven KPIs, followed by supplier comparisons and a monthly delivery trend. Hover over chart marks to inspect values.

## Data source
- [Supply Chain Dataset — Purchase Orders, Lead Times and Stockouts](https://databasesample.com/datasets/supply-chain-dataset-purchase-orders-lead-times-and-stockouts)
- Prepared source: `round1/data/processed/procurement_analysis.csv`.
- Synthetic historical data: 840 purchase orders, 12 suppliers, 2025. Not actual OBI operational data.
- Tableau extract: 840 rows and 33 fields, as shown in the data source view.

## KPI definitions and rationale

| KPI | Result | Definition and business relevance |
|---|---:|---|
| Total Purchase Orders | 840 | Distinct purchase order IDs; establishes transaction volume. |
| Total Procurement Value | 15.42M | Sum of order value; indicates purchasing exposure. Currency unspecified. |
| Delayed Orders | 672 | Distinct orders flagged as delayed; quantifies exceptions. |
| Late Delivery Rate | 80% | Delayed orders / total orders; measures delivery reliability. |
| On-Time Delivery Rate | 20% | 1 minus late delivery rate; complements reliability assessment. |
| Stockout-Affected Orders | 260 | Distinct orders flagged as having stockouts; indicates affected transactions. |
| Total Stockout Days | 2,517 | Sum of calculated stockout days across orders; indicates cumulative exposure, not distinct calendar days. |

Rate calculations assume one record per purchase order in the prepared dataset.

## Visualisations and findings
- **Late Delivery Rate by Supplier:** descending horizontal bar chart; Doyle Group has the highest observed rate (94.4%).
- **Stockout Days by Supplier:** descending horizontal bar chart; Vandervort - Ankunding has the highest calculated total (617 days).
- **Monthly Delivery Performance:** line chart of late delivery rates grouped by order month; March has the highest observed rate (93.0%).

These views help prioritise supplier investigations and provide context for the AI procurement exception assistant. They do not establish the causes of delays.

## Limitations
Historical synthetic data cannot establish actual retailer performance, future delays, live inventory availability or realised losses. Stockout days are modelled from delivery delays and safety cover, rather than independently observed inventory events. The dashboard is descriptive decision support; the AI workflow is a separate component.

## Evidence and reproducibility
- Published link above; publication confirmed by the project author.
- Store the downloaded Tableau packaged workbook (.twbx) in `round1/dashboard/` and a full dashboard screenshot in `round1/dashboard/screenshots/`.
- Open the packaged workbook in Tableau to inspect worksheets and calculations. If prompted for the source CSV, reconnect to the prepared file listed above.
- Results documented from the dashboard and worksheet screenshots; independent rendering of the published interactive page was unavailable during documentation.
