import json
from pathlib import Path
from typing import TypedDict

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END

from procurement_logic import (
    load_data,
    prepare_orders,
    get_critical_orders,
    get_supplier_history,
    get_supplier_history_90_days,
    get_alternative_suppliers
)

ROOT = Path(__file__).resolve().parents[2]
load_dotenv(ROOT / ".env")

model = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)


# Define the workflow state
class ProcurementState(TypedDict, total=False):
    po_id: int
    order: dict
    supplier_history: dict
    supplier_history_90_days: dict
    alternative_suppliers: list
    report: str
    error: str


# Node 1: Retrieve procurement evidence
def retrieve_evidence(state: ProcurementState):

    data = prepare_orders(load_data())

    selected = data[
        data["purchase_order_id"] == state["po_id"]
    ]

    if selected.empty:
        return {"error": "Purchase order not found."}

    row = selected.iloc[0]
    order = json.loads(row.to_json())

    history = get_supplier_history(
        data,
        row["supplier_id"],
        row["actual_delivery_date"]
    )

    recent_history = get_supplier_history_90_days(
        data,
        row["supplier_id"],
        row["actual_delivery_date"]
    )

    alternatives = get_alternative_suppliers(data, row)

    return {
        "order": order,
        "supplier_history": history,
        "supplier_history_90_days": recent_history,
        "alternative_suppliers": alternatives
    }


# Node 2: Generate the AI report
def generate_report(state: ProcurementState):

    evidence = {
        "purchase_order": state["order"],
        "supplier_history": state["supplier_history"],
        "supplier_history_90_days":
            state["supplier_history_90_days"],
        "alternative_suppliers":
            state["alternative_suppliers"]
    }

    prompt = f"""
You are a senior procurement decision-support assistant
for a large DIY and home-improvement retailer.

Analyse the following synthetic procurement evidence:

{json.dumps(evidence, indent=2)}

Generate a concise, actionable management report with
exactly these seven sections:

1. Procurement Risk Summary
2. Delivery Performance and Modelled Stockout Exposure
3. Historical Supplier Performance
4. Alternative Supplier Assessment
5. Prioritised Procurement Mitigation Plan
6. Draft Supplier Communication
7. Data Limitations and Human Review

MANDATORY RULES

DATA ACCURACY
- Use only the supplied evidence.
- All selected orders are completed historical deliveries.
- Never describe them as recent, current or outstanding.
- Do not invent delay causes, inventory balances,
  financial losses or supplier availability.

RISK AND PRIORITISATION
- Preserve the Python-calculated severity and priority score.
- Explain the priority score as modelled stockout days
  multiplied by daily demand.
- Describe all stockout figures as modelled exposure.
- Never claim actual stockouts or lost sales occurred.

SUPPLIER PERFORMANCE
- Report historical order counts, delayed orders,
  late delivery rates and average delays.
- Compare longer-term history with the preceding 90 days.
- The reference date is the selected order's actual
  delivery date, not today's date.
- Delivery timeliness is not OTIF.
- Identify insufficient historical evidence.

ALTERNATIVE SUPPLIER ASSESSMENT
- Explicitly state the number of alternative suppliers.
- If candidates exist, assess up to three leading candidates
  by name using the supplied ranking.
- Compare historical order counts, late delivery rates,
  average delays and quoted lead times.
- Clearly communicate limited evidence where applicable.
- Current supplier history covers all items, while alternative
  supplier evidence covers the same item before the expected
  delivery date. These are not directly comparable.
- Never state that alternatives are unavailable when
  alternative supplier records exist.
- Historical candidates are not confirmed replacements.
- Verify availability, capacity, pricing, quality,
  qualification and contractual requirements before switching.
- If no candidates exist, recommend external sourcing research.

MITIGATION PLAN
- Provide specific, prioritised actions with responsible
  roles and suggested implementation timeframes.
- HIGH: assess alternative sourcing, dual sourcing,
  expedited or partial deliveries for future orders,
  and inventory protection measures.
- MEDIUM: assess lead-time adjustments, replenishment
  planning and supplier performance monitoring.
- LOW: routine monitoring unless supplier history
  indicates a wider reliability concern.
- Explain why each recommended action is appropriate.
- Focus on preventing future disruptions.
- Never recommend changing an already completed order.

SUPPLIER COMMUNICATION
- Draft a professional email in English where justified.
- For existing suppliers, request clarification and
  preventive commitments for future deliveries.
- For alternative suppliers, consider requesting
  availability, capacity, lead times and commercial terms.
- Do not invent quantities, prices or delivery commitments.
- Clearly label communication as a draft for human review.

GOVERNANCE
- Explicitly state that the analysis uses synthetic
  historical data.
- Explain relevant evidence limitations.
- All recommendations require human review and approval.
- No purchasing decisions, supplier changes or emails
  are executed automatically.
"""
    response = model.invoke(prompt)

    return {"report": response.content}


# Route invalid purchase orders without calling the LLM
def check_evidence(state: ProcurementState):
    if state.get("error"):
        return "stop"
    return "analyse"


# Build the LangGraph workflow
builder = StateGraph(ProcurementState)

builder.add_node("retrieve_evidence", retrieve_evidence)
builder.add_node("generate_report", generate_report)

builder.add_edge(START, "retrieve_evidence")

builder.add_conditional_edges(
    "retrieve_evidence",
    check_evidence,
    {
        "stop": END,
        "analyse": "generate_report"
    }
)

builder.add_edge("generate_report", END)

workflow = builder.compile()


# Test the workflow using the highest-priority order
if __name__ == "__main__":

    data = prepare_orders(load_data())
    critical = get_critical_orders(data)

    top_po = int(critical.iloc[0]["purchase_order_id"])

    print(f"\nAutomatically selected PO: {top_po}\n")

    result = workflow.invoke({"po_id": top_po})

    if result.get("error"):
        print(result["error"])
    else:
        print(result["report"])