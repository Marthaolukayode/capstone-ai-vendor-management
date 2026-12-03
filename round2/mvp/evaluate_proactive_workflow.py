
import os
import json
import time
from pathlib import Path

import pandas as pd

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[2]

load_dotenv(ROOT / ".env")

# Separate MVP monitoring from Round 1
os.environ.pop("LANGSMITH_AGENT_ID", None)
os.environ.pop("LANGSMITH_AGENT_ENVIRONMENT", None)

os.environ["LANGSMITH_TRACING"] = "true"
os.environ["LANGSMITH_PROJECT"] = "procurement-proactive-mvp-v2"

from langsmith import traceable

from procurement_logic import (
    load_data,
    prepare_orders,
    get_supplier_history,
    get_supplier_history_90_days,
    get_alternative_suppliers
)

from proactive_workflow import proactive_workflow


BASE = Path(__file__).resolve().parent

open_orders = pd.read_csv(
    BASE / "open_purchase_orders.csv"
)

historical = prepare_orders(load_data())

# Retest the same six baseline purchase orders

baseline_ids = [1009, 1010, 1021, 1022, 1020, 1013]

test_orders = (
    open_orders
    .set_index("purchase_order_id", drop=False)
    .loc[baseline_ids]
    .reset_index(drop=True)
)


def prepare_evidence(order):

    as_of_date = order["simulation_date"]

    history = get_supplier_history(
        historical,
        order["supplier_id"],
        as_of_date
    )

    recent_history = get_supplier_history_90_days(
        historical,
        order["supplier_id"],
        as_of_date
    )

    sourcing_order = order.copy()

    sourcing_order["expected_delivery_date"] = as_of_date

    alternatives = get_alternative_suppliers(
        historical,
        sourcing_order
    )

    alternative_table = pd.DataFrame(alternatives)

    if not alternative_table.empty:

        alternative_table["indicative_lead_days"] = (
            alternative_table["average_quoted_lead_days"]
            + alternative_table["average_delay_days"]
        )

        alternative_table["within_inventory_coverage"] = (
            alternative_table["indicative_lead_days"]
            <= order["inventory_coverage_days"]
        ).map({True: "Yes", False: "No"})

    return {
        "simulated_open_order": json.loads(order.to_json()),
        "supplier_history": history,
        "supplier_history_90_days": recent_history,
        "alternative_suppliers": json.loads(
            alternative_table.to_json(orient="records")
        )
    }


@traceable(name="Proactive MVP Evaluation")
def evaluate_order(evidence):

    start = time.perf_counter()

    result = proactive_workflow.invoke({
        "evidence": evidence
    })

    latency = time.perf_counter() - start

    return {
        "report": result["report"],
        "latency_seconds": round(latency, 2),
        "validation": result["validation"]
    }


results = []
evaluation_cases = []

for _, order in test_orders.iterrows():

    po_id = order["purchase_order_id"]

    print(
        f"\nEvaluating PO{po_id} "
        f"| Risk: {order['severity']}"
    )

    evidence = prepare_evidence(order)

    evaluation_cases.append(evidence)

    try:

        result = evaluate_order(evidence)

        results.append({
            "purchase_order_id": po_id,
            "expected_severity": order["severity"],
            "expected_delay_days": order["anticipated_delay_days"],
            "expected_stockout_days": order["potential_stockout_days"],
            "expected_priority_score": order["priority_score"],
            "latency_seconds": result["latency_seconds"],
            "execution_status": "Success",
            "automated_validation": (
            "Pass" if result["validation"]["passed"]
                else "Fail"
            ),
            "validation_checks": json.dumps(
                result["validation"]["checks"]
            ),
            "failed_checks": ", ".join(
                result["validation"]["failed_checks"]
            ),
            "factual_accuracy": "Pending review",
            "mitigation_quality": "Pending review",
            "risk_appropriateness": "Pending review",
            "groundedness": "Pending review",
            "responsible_ai": "Pending review",
            "generated_report": result["report"]
        })

        print(
            f"Success | "
            f"{result['latency_seconds']} seconds"
        )

    except Exception as error:

        results.append({
            "purchase_order_id": po_id,
            "expected_severity": order["severity"],
            "execution_status": "Failed",
            "error": str(error)
        })

        print(f"Failed: {error}")


# Save evaluation evidence

output_folder = ROOT / "round2" / "langsmith"

output_folder.mkdir(parents=True, exist_ok=True)

results_df = pd.DataFrame(results)

results_df.to_csv(
    output_folder / "proactive_evaluation_results.csv",
    index=False
)

with open(
    output_folder / "proactive_evaluation_dataset.json",
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        evaluation_cases,
        file,
        indent=2,
        default=str
    )


print("\n--- MVP Evaluation Summary ---")

print(results_df[[
    "purchase_order_id",
    "expected_severity",
    "execution_status"
]].to_string(index=False))

print("\nExecution status:")

print(results_df["execution_status"].value_counts())

if "latency_seconds" in results_df.columns:

    print(
        f"\nAverage latency: "
        f"{results_df['latency_seconds'].mean():.2f} seconds"
    )

print(f"\nEvaluation files saved to: {output_folder}")

if "automated_validation" in results_df.columns:

    print("\nAutomated metric validation:")

    print(
        results_df["automated_validation"]
        .value_counts(dropna=False)
    )

print("\nLangSmith project: procurement-proactive-mvp-v2")
