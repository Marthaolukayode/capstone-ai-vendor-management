
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]

data = pd.read_csv(
    ROOT / "round1/data/processed/procurement_analysis.csv"
)

# Exclude previously tested purchase orders
data = data[~data["purchase_order_id"].isin([1, 2, 5])].copy()

# Define expected severity using deterministic rules
def classify_severity(row):
    if row["stockout_days"] > 0:
        return "High"
    elif row["delay_days"] > 0:
        return "Medium"
    return "Low"

data["severity"] = data.apply(classify_severity, axis=1)

# Select 10 purchase orders per severity category
samples = []

for severity in ["High", "Medium", "Low"]:
    group = data[data["severity"] == severity]
    samples.append(
        group.sample(n=min(10, len(group)), random_state=42)
    )

evaluation = pd.concat(samples, ignore_index=True)

evaluation["supplier_risk"] = "Insufficient Data"

evaluation = evaluation[
    [
        "purchase_order_id",
        "severity",
        "delay_days",
        "stockout_days",
        "supplier_risk"
    ]
].rename(columns={"purchase_order_id": "po_id"})

output = ROOT / "round1/langsmith/procurement_unseen_evaluation_dataset.csv"

evaluation.to_csv(output, index=False)

print("\nEvaluation dataset created:")
print(evaluation.to_string(index=False))

print("\nSeverity distribution:")
print(evaluation["severity"].value_counts())

print(f"\nTotal test cases: {len(evaluation)}")
print(f"Saved to: {output}")
