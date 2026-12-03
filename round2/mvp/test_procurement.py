from procurement_logic import (
    load_data,
    prepare_orders,
    get_critical_orders,
    get_supplier_history
)

data = prepare_orders(load_data())

# Test 1: Dataset completeness
assert len(data) == 840
print("PASS: Dataset contains 840 purchase orders")

# Test 2: Severity distribution
assert (data["severity"] == "High").sum() == 260
assert (data["severity"] == "Medium").sum() == 412
assert (data["severity"] == "Low").sum() == 168
print("PASS: Severity distribution is correct")

# Test 3: Previously misclassified PO147
po147 = data.loc[data["purchase_order_id"] == 147].iloc[0]

assert po147["severity"] == "Medium"
assert po147["delay_days"] == 1
assert po147["stockout_days"] == 0
print("PASS: PO147 correctly classified as Medium")

# Test 4: Critical order ranking
critical = get_critical_orders(data)

assert len(critical) == 10
assert (critical["severity"] == "High").all()
assert critical["priority_score"].is_monotonic_decreasing
assert critical.iloc[0]["purchase_order_id"] == 648
assert critical.iloc[0]["priority_score"] == 3686
print("PASS: Top 10 critical orders correctly ranked")

# Test 5: Supplier history
po648 = critical.iloc[0]

history = get_supplier_history(
    data,
    po648["supplier_id"],
    po648["actual_delivery_date"]
)

assert history["total_orders"] > 0
assert history["delayed_orders"] <= history["total_orders"]

assert abs(
    history["late_delivery_rate"]
    + history["on_time_delivery_rate"] - 100
) < 0.02

print("PASS: Supplier history consistency checks")

print("\nSupplier:", po648["supplier_name"])

for key, value in history.items():
    print(f"{key}: {value}")

# Test 6: Unknown supplier
unknown = get_supplier_history(data, -1, "2026-01-01")

assert unknown["total_orders"] == 0
print("\nPASS: Unknown supplier handled correctly")

print("\nAll 6 tests passed successfully.")

from procurement_logic import get_alternative_suppliers

order = data[data["purchase_order_id"] == 648].iloc[0]

alternatives = get_alternative_suppliers(data, order)

print("\nAlternative Supplier Assessment")
print("Purchase Order:", order["purchase_order_id"])
print("Item:", order["item_label"])
print("Current Supplier:", order["supplier_name"])

if alternatives:
    import pandas as pd
    print(pd.DataFrame(alternatives).to_string(index=False))
else:
    print("No historical alternative suppliers found.")

assert all(
    supplier["supplier_id"] != order["supplier_id"]
    for supplier in alternatives
)

print("\nAlternative supplier exclusion test passed.")