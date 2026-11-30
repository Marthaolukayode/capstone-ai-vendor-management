from pathlib import Path
import pandas as pd

# 1. Define folder paths
base = Path(__file__).resolve().parents[1]
raw = base / "data" / "raw"
processed = base / "data" / "processed"

# 2. Load the three datasets
items = pd.read_csv(raw / "items.csv")
suppliers = pd.read_csv(raw / "suppliers.csv")
orders = pd.read_csv(raw / "purchase_orders.csv")

# 3. Validate data quality
for name, df in [
    ("Items", items),
    ("Suppliers", suppliers),
    ("Purchase orders", orders)
]:
    print(f"\n{name}: {len(df)} records")
    print("Missing values:", df.isna().sum().sum())
    print("Duplicates:", df.duplicated().sum())

    assert df["id"].is_unique
    assert not df.isna().any().any()
    assert not df.duplicated().any()

assert orders["supplier_id"].isin(suppliers["id"]).all()
assert orders["item_id"].isin(items["id"]).all()

# 4. Prepare tables for joining
items = items.rename(columns={
    "id": "item_id",
    "unit_cost": "catalogue_unit_cost",
    "safety_cover_days": "item_safety_cover_days"
})

suppliers = suppliers.rename(columns={
    "id": "supplier_id",
    "quoted_lead_days": "supplier_quoted_lead_days"
})

orders = orders.rename(columns={
    "id": "purchase_order_id"
})

# 5. Combine the three tables
df = orders.merge(
    suppliers, on="supplier_id",
    how="left", validate="many_to_one"
)

df = df.merge(
    items, on="item_id",
    how="left", validate="many_to_one"
)

# 6. Calculate procurement metrics
df["ordered_on"] = pd.to_datetime(df["ordered_on"])

df["expected_delivery_date"] = (
    df["ordered_on"]
    + pd.to_timedelta(df["quoted_lead_days"], unit="D")
)

df["actual_delivery_date"] = (
    df["ordered_on"]
    + pd.to_timedelta(df["actual_lead_days"], unit="D")
)

df["is_delayed"] = df["delay_days"] > 0

df["stockout_days"] = (
    -df["cover_margin_days"]
).clip(lower=0)

df["has_stockout"] = df["stockout_days"] > 0

df["delivery_status"] = df["is_delayed"].map({
    True: "Delayed",
    False: "On time"
})

# 7. Export the combined dataset
processed.mkdir(parents=True, exist_ok=True)

output = processed / "procurement_analysis.csv"
df.to_csv(output, index=False)

# 8. Display summary results
print("\n--- Procurement Summary ---")
print("Total orders:", len(df))
print("Delayed orders:", df["is_delayed"].sum())
print("Late delivery rate:", df["is_delayed"].mean() * 100)
print("Orders with stockouts:", df["has_stockout"].sum())
print("Total stockout days:", df["stockout_days"].sum())
print("Total order value:", round(df["order_value"].sum(), 2))
print("\nFile saved to:", output)