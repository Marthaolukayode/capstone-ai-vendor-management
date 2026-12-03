def get_data_sources(order):

    return f"""
## Data Sources and Methodology

**Original dataset:** DatabaseSample — Supply Chain Dataset:
Purchase Orders, Lead Times and Stockouts.

**Source URL:**
https://databasesample.com/datasets/supply-chain-dataset-purchase-orders-lead-times-and-stockouts

**Dataset licence:** CC0 1.0 Public Domain.

**Historical dataset:** 840 synthetic purchase orders,
12 suppliers and 30 products.

**Open-order dataset:** 30 rule-based simulated purchase
orders generated using Python.

**Simulation date:** {order['simulation_date']}

**Simulated purchase order:** {order['purchase_order_id']}

**Original source purchase order:** {order['source_purchase_order_id']}

**Data generation methodology:**
Supplier, product and demand information originates from
the historical dataset. Expected delivery dates, anticipated
delays and inventory coverage are simulated.

**Risk calculation methodology:**
Risk severity, potential stockout days and priority scores
are calculated using deterministic Python business rules.

**AI model:** OpenAI GPT-4o-mini.

**AI responsibility:** Evidence interpretation and
preventive procurement recommendations.

**Disclaimer:** This report uses synthetic and simulated
data for demonstration purposes. No actual OBI, live ERP
or confidential supplier data is used. Anticipated delays
are simulated inputs, not AI predictions. All recommendations
require human review and approval.
"""