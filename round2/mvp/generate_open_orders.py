from pathlib import Path
import pandas as pd
import random

from procurement_logic import load_data

random.seed(42)

# Output location
OUTPUT_PATH = Path(__file__).resolve().parent / "open_purchase_orders.csv"

# Load existing historical procurement data
historical = load_data()

# Simulated monitoring date
simulation_date = pd.Timestamp("2026-12-02")

# Select 30 existing orders as source records
source_orders = historical.sample(n=30, random_state=42)

open_orders = []

for i, (_, row) in enumerate(source_orders.iterrows()):

    days_until_due = random.randint(3, 10)
    expected_delivery = simulation_date + pd.Timedelta(
        days=days_until_due
    )

    # Create controlled risk scenarios
    if i < 10:
        anticipated_delay = random.randint(15, 30)
        safety_buffer = random.randint(2, 8)

    elif i < 20:
        anticipated_delay = random.randint(1, 5)
        safety_buffer = random.randint(6, 12)

    else:
        anticipated_delay = 0
        safety_buffer = random.randint(5, 15)

    inventory_coverage = days_until_due + safety_buffer

    anticipated_delivery = expected_delivery + pd.Timedelta(
        days=anticipated_delay
    )

    stockout_days = max(
        0,
        days_until_due + anticipated_delay - inventory_coverage
    )

    if stockout_days > 0:
        severity = "High"
    elif anticipated_delay > 0:
        severity = "Medium"
    else:
        severity = "Low"

    priority_score = stockout_days * row["daily_demand"]

    open_orders.append({
        "purchase_order_id": 1001 + i,
        "source_purchase_order_id": row["purchase_order_id"],
        "supplier_id": row["supplier_id"],
        "supplier_name": row["supplier_name"],
        "item_id": row["item_id"],
        "item_label": row["item_label"],
        "warehouse": row["warehouse"],
        "quantity": row["quantity"],
        "daily_demand": row["daily_demand"],
        "quoted_lead_days": row["quoted_lead_days"],
        "order_status": "Open",
        "simulation_date": simulation_date.date(),
        "expected_delivery_date": expected_delivery.date(),
        "anticipated_delivery_date": anticipated_delivery.date(),
        "days_until_due": days_until_due,
        "anticipated_delay_days": anticipated_delay,
        "inventory_coverage_days": inventory_coverage,
        "safety_cover_days": safety_buffer,
        "potential_stockout_days": stockout_days,
        "severity": severity,
        "priority_score": priority_score,
        "data_source": "Simulated from historical procurement dataset"
    })

# Create and save the dataset
df = pd.DataFrame(open_orders)

df = df.sort_values(
    "priority_score",
    ascending=False
)

df.to_csv(OUTPUT_PATH, index=False)

# Validate generated scenarios
assert len(df) == 30
assert df["purchase_order_id"].is_unique
assert df["severity"].value_counts().to_dict() == {
    "High": 10,
    "Medium": 10,
    "Low": 10
}

print("\nSynthetic open-order dataset created successfully.")
print(f"\nSaved to: {OUTPUT_PATH}")
print(f"\nTotal open orders: {len(df)}")

print("\nSeverity distribution:")
print(df["severity"].value_counts())

print("\nTop 10 critical open orders:")

print(df.head(10)[[
    "purchase_order_id",
    "supplier_name",
    "anticipated_delay_days",
    "potential_stockout_days",
    "severity",
    "priority_score"
]].to_string(index=False))