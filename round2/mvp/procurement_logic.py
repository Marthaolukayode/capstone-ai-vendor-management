from pathlib import Path
import pandas as pd

# Locate the existing Round 1 dataset
ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = (
    ROOT / "round1/data/processed/procurement_analysis.csv"
)


def load_data():
    """Load the prepared procurement dataset."""
    return pd.read_csv(DATA_PATH)


def calculate_severity(row):
    """Classify exceptions using fixed business rules."""
    if row["stockout_days"] > 0:
        return "High"
    elif row["delay_days"] > 0:
        return "Medium"
    return "Low"


def prepare_orders(data):
    """Calculate exception severity and priority."""
    data = data.copy()

    data["stockout_days"] = (
        data["delay_days"] - data["safety_cover_days"]
    ).clip(lower=0)

    data["severity"] = data.apply(
        calculate_severity, axis=1
    )

    data["priority_score"] = (
        data["stockout_days"] * data["daily_demand"]
    )

    return data


def get_critical_orders(data, limit=10):
    """Identify and rank the most critical orders."""
    critical = data[data["severity"] == "High"]

    return critical.sort_values(
        by=["priority_score", "delay_days", "purchase_order_id"],
        ascending=[False, False, True]
    ).head(limit)


def get_supplier_history(data, supplier_id, as_of_date):
    """Calculate supplier performance from earlier receipts."""

    receipt_dates = pd.to_datetime(
        data["actual_delivery_date"]
    )

    history = data[
        (data["supplier_id"] == supplier_id)
        & (receipt_dates < pd.Timestamp(as_of_date))
    ]

    total = len(history)

    if total == 0:
        return {
            "total_orders": 0,
            "status": "Insufficient historical data"
        }

    delayed = int((history["delay_days"] > 0).sum())

    return {
        "total_orders": total,
        "delayed_orders": delayed,
        "late_delivery_rate": round(delayed / total * 100, 2),
        "on_time_delivery_rate": round(
            (total - delayed) / total * 100, 2
        ),
        "average_delay_days": round(
            float(history["delay_days"].mean()), 2
        ),
        "total_stockout_days": int(
            history["stockout_days"].sum()
        )
    }
def get_supplier_history_90_days(data, supplier_id, as_of_date):
    """Calculate supplier performance over the preceding 90 days."""

    end_date = pd.Timestamp(as_of_date)
    start_date = end_date - pd.Timedelta(days=90)

    receipt_dates = pd.to_datetime(data["actual_delivery_date"])

    recent_data = data[
        (receipt_dates >= start_date)
        & (receipt_dates < end_date)
    ]

    return get_supplier_history(
        recent_data,
        supplier_id,
        as_of_date
    )


def get_alternative_suppliers(data, order):
    as_of_date = pd.Timestamp(order["expected_delivery_date"])

    receipt_dates = pd.to_datetime(
        data["actual_delivery_date"]
    )

    history = data[
        (data["item_id"] == order["item_id"])
        & (receipt_dates < as_of_date)
    ]

    alternatives = history[
        history["supplier_id"] != order["supplier_id"]
    ]

    results = []

    for supplier_id, group in alternatives.groupby("supplier_id"):
        total = len(group)
        delayed = int((group["delay_days"] > 0).sum())

        results.append({
            "supplier_id": int(supplier_id),
            "supplier_name": group["supplier_name"].iloc[0],
            "historical_orders": total,
            "late_delivery_rate": round(
                delayed / total * 100, 2
            ),
            "average_delay_days": round(
                float(group["delay_days"].mean()), 2
            ),
            "average_quoted_lead_days": round(
                float(group["quoted_lead_days"].mean()), 2
            ),
            "modelled_stockout_days": int(
                group["stockout_days"].sum()
            ),
            "evidence_strength": (
                "Limited" if total < 5 else "Moderate"
            ),
        })

    if not results:
        return []

    ranked = pd.DataFrame(results).sort_values(
        by=[
            "late_delivery_rate",
            "average_delay_days",
            "average_quoted_lead_days",
            "historical_orders",
        ],
        ascending=[True, True, True, False],
    )

    return ranked.to_dict("records")


if __name__ == "__main__":

    data = prepare_orders(load_data())
    critical_orders = get_critical_orders(data)

    print("\nException severity distribution:")
    print(data["severity"].value_counts())

    print("\nTop 10 critical purchase orders:")

    columns = [
        "purchase_order_id",
        "supplier_name",
        "item_label",
        "delay_days",
        "stockout_days",
        "daily_demand",
        "severity",
        "priority_score"
    ]

    print(critical_orders[columns].to_string(index=False))