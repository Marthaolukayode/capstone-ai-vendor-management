# Dataset Documentation

## Source

- Dataset: Supply chain dataset: purchase orders, lead times and stockouts
- Publisher: DatabaseSample
- URL: https://databasesample.com/datasets/supply-chain-dataset-purchase-orders-lead-times-and-stockouts
- Version: 1, published 17 October 2026
- Licence: CC0 1.0 Public Domain, as displayed on the source page
- Data type: Synthetic
- Order period: 1 January–31 December 2025

## Selection rationale

The dataset represents procurement transactions for products relevant to DIY retail, including fasteners and hardware. It supports supplier delivery performance, procurement expenditure and modelled stockout impact analysis. The data will support a Tableau dashboard and an AI-assisted procurement exception workflow for a hypothetical large retailer inspired by OBI.

## Data structure and validation

| File | Rows | Columns | Missing values | Duplicate rows |
|---|---:|---:|---:|---:|
| items.csv | 30 | 8 | 0 | 0 |
| suppliers.csv | 12 | 6 | 0 | 0 |
| purchase_orders.csv | 840 | 15 | 0 | 0 |
| Total | 882 | | 0 | 0 |

All three primary ID columns are unique. All purchase order supplier and item references match their respective master tables.

Relationships:
- `purchase_orders.supplier_id` → `suppliers.id` (many-to-one)
- `purchase_orders.item_id` → `items.id` (many-to-one)

## Initial findings

| Metric | Value | Calculation |
|---|---:|---|
| Purchase orders | 840 | Row count |
| Delayed orders | 672 | delay_days > 0 |
| Late delivery rate | 80% | Delayed orders / total orders |
| Orders with modelled stockouts | 260 | cover_margin_days < 0 |
| Modelled stockout days | 2,517 | Sum of negative cover margins expressed as positive days |
| Total order value | 15,424,478.90 | Sum of order_value; currency unspecified |

## Limitations

- The data is invented and does not represent actual OBI operations.
- Delays are generated from supplier-specific factors; early deliveries are not modelled.
- Stockout days are calculated from delay and safety cover, not observed inventory movements. Aggregated days are order-level totals, not unique calendar days.
- No live order status, partial receipts, actual supplier explanations or verified financial losses are available.
- Currency is unspecified; monetary figures must not be labelled as euros without an explicit scenario assumption.
- Results demonstrate feasibility, not real-world predictive accuracy or realised ROI.

## Data preparation — Completed

The original CSV files are preserved in `data/raw/`. Python and pandas were used to validate data quality and relationships, join the three tables, calculate exception indicators and derive delivery dates.

The processed dataset contains 840 purchase orders and is saved as `data/processed/procurement_analysis.csv`. It supports the Tableau dashboard, n8n workflow and LangSmith evaluation.

Data preparation and export are completed.