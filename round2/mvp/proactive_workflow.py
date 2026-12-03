
import json
import re
from typing import TypedDict

from langgraph.graph import StateGraph, START, END

from ai_workflow import model


class ProactiveState(TypedDict, total=False):

    evidence: dict
    report: str
    validation: dict


def validate_evidence(state: ProactiveState):

    evidence = state["evidence"]

    required_fields = [
        "simulated_open_order",
        "supplier_history",
        "supplier_history_90_days",
        "alternative_suppliers"
    ]

    for field in required_fields:

        if field not in evidence:
            raise ValueError(f"Missing evidence: {field}")

    order = evidence["simulated_open_order"]

    if order["order_status"] != "Open":
        raise ValueError("An open purchase order is required.")

    return {"evidence": evidence}


def generate_mitigation_plan(state: ProactiveState):

    evidence = state["evidence"]

    prompt = f"""
You are a senior procurement decision-support assistant.

Analyse the following simulated open purchase order
using only the supplied evidence.

{json.dumps(evidence, indent=2)}

Generate a concise management report containing:

1. Proactive Risk Summary
2. Potential Stockout Exposure
3. Supplier Reliability Assessment
4. Alternative Supplier Assessment
5. Prioritised Preventive Mitigation Plan
6. Draft Supplier Communication
7. Data Limitations and Human Review


Mandatory rules:

DATA ACCURACY

- This is a simulated open order, not a real transaction.
- Anticipated delays are simulated inputs, not AI predictions.
- Preserve Python-calculated severity, dates and risk metrics.
- In the Proactive Risk Summary, explicitly include:
  Risk severity: [value]
  Anticipated delay: [value] days
  Inventory coverage: [value] days
  Potential stockout: [value] days
  Daily demand: [value] units per day
  Priority score: [value]
- Include all six metrics, even when values are zero.
- Compare durations in days only with other durations in days.
- Never compare inventory coverage days with daily demand.
- Describe stockout exposure as conditional, not actual.
- Do not invent delay causes, inventory or financial losses.
- Potential stockout days represent the duration of a
  possible inventory shortage, not the time until it begins.
- Calculate the potential stockout duration as days until
  expected delivery plus anticipated delay minus inventory
  coverage, with a minimum of zero.
- Never describe a potential stockout of 25 days as a
  stockout occurring in 25 days.

SUPPLIER PERFORMANCE

- Distinguish historical supplier statistics from simulated
  open-order inputs.
- Include historical order counts, delayed order counts,
  late delivery rates and average delay.
- The preceding 90-day history applies only to the
  current supplier, not alternative suppliers.
- If the preceding 90-day order count is zero, state:
  "No recent supplier performance evidence is available
  in the supplied dataset."
- Missing records do not prove that no orders were placed.
- Do not interpret missing evidence as good or bad
  supplier performance.

ALTERNATIVE SOURCING

- Use the calculated indicative lead times.
- Compare indicative lead times with inventory coverage.
- Prioritise up to three relevant sourcing candidates.
- For every recommended candidate, explicitly include:
  Supplier name
  Number of historical orders
  Historical late delivery rate
  Indicative lead time in days
  Within inventory coverage: Yes or No
  Evidence strength
- Do not omit historical sample counts.
- Distinguish same-item alternative supplier history
  from the current supplier's overall historical performance.
- If no candidate fits the inventory coverage, state that
  none meets the requirement based on historical estimates.
- Do not rule out expedited delivery or partial shipments.
- Never assume supplier availability or confirmed capacity.

MITIGATION

- Tailor recommendations to the selected risk severity.
- For High risk, consider expedited delivery, partial
  shipments, inventory transfers and alternative sourcing.
- For Medium risk, prioritise preventive monitoring and
  supplier confirmation.
- For Low risk, recommend routine monitoring unless
  additional evidence justifies intervention.
- Assign responsible roles and suggested timeframes.
- Prioritise immediate investigation for critical risks.

GOVERNANCE

- Draft supplier communication only when justified.
- Clearly label communication as a draft.
- Do not invent commitments or confirmed delivery dates.
- All recommendations require human review and approval.
- Never execute purchasing decisions or communications.

FINAL ACCURACY CHECK

Before returning the report:

- Verify that all six mandatory metrics are present.
- Verify that numerical values match the supplied evidence.
- Verify that measurement units are consistent.
- Verify that every recommended alternative supplier
  includes its historical sample count.
- Verify that missing historical evidence is not
  misrepresented.
- Remove unsupported factual claims.
"""

    response = model.invoke(prompt)

    return {"report": response.content}


def validate_report(state: ProactiveState):

    order = state["evidence"]["simulated_open_order"]

    report = state["report"].replace("**", "").replace("`", "")

    expected_metrics = {
        "Risk severity": order["severity"],
        "Anticipated delay": order["anticipated_delay_days"],
        "Inventory coverage": order["inventory_coverage_days"],
        "Potential stockout": order["potential_stockout_days"],
        "Daily demand": order["daily_demand"],
        "Priority score": order["priority_score"]
    }

    checks = {}

    for label, expected in expected_metrics.items():

        pattern = (
            rf"^\s*[-*]?\s*{re.escape(label)}\s*:"
            rf"\s*{re.escape(str(expected))}(?![\w.,])"
        )

        checks[label] = bool(
            re.search(
                pattern,
                report,
                re.IGNORECASE | re.MULTILINE
            )
        )

    failed_checks = [
        label for label, passed in checks.items()
        if not passed
    ]

    validation = {
        "passed": all(checks.values()),
        "checks": checks,
        "failed_checks": failed_checks
    }

    if failed_checks:

        warning = (
            "\n\n**Automated validation warning:** "
            "The following metrics require manual verification: "
            + ", ".join(failed_checks)
        )

        return {
            "validation": validation,
            "report": state["report"] + warning
        }

    return {"validation": validation}



# Build LangGraph workflow

builder = StateGraph(ProactiveState)

builder.add_node(
    "validate_evidence",
    validate_evidence
)

builder.add_node(
    "generate_mitigation_plan",
    generate_mitigation_plan
)

builder.add_node(
    "validate_report",
    validate_report
)

builder.add_edge(START, "validate_evidence")

builder.add_edge(
    "validate_evidence",
    "generate_mitigation_plan"
)

builder.add_edge(
    "generate_mitigation_plan",
    "validate_report"
)

builder.add_edge("validate_report", END)

proactive_workflow = builder.compile()
