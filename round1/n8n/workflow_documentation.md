# n8n POC --- Procurement Exception & Supplier Risk Assistant

## Purpose and scope

The POC supports procurement managers in a fictional large retail
enterprise. It retrieves a historical purchase order from a synthetic
dataset, explains delivery exceptions and calculated stockout exposure,
and recommends proportionate actions for human review. It does not
execute procurement decisions or connect to a live ERP.

## Architecture

Form Trigger → Google Sheets (Get Row(s)) → Purchase Order Found? (IF)

-   True → Procurement Risk Analysis (Basic LLM Chain, OpenAI
    GPT-4o-mini) → Display Procurement Report (HTML Form Ending).
-   False → Purchase Order Not Found (Form Ending); no LLM call
    required.

## Configuration and execution

1.  Import `workflow.json` into n8n.
2.  Configure your own Google Sheets OAuth and OpenAI credentials. Do
    not commit API keys or OAuth secrets.
3.  Import `../data/processed/procurement_analysis.csv` into a Google
    spreadsheet named `Procurement Analysis Dataset`, with a worksheet
    named `Procurement_Data`, or update the node to match your
    spreadsheet.
4.  Configure Get Row(s) to filter `purchase_order_id` using the form's
    `Purchase Order ID` field. Enable Always Output Data so missing
    records reach the IF node.
5.  Configure the IF node to check whether `purchase_order_id` is
    present. Connect the true and false branches as described above.
6.  Select GPT-4o-mini in the OpenAI Chat Model node and connect it to
    the Basic LLM Chain.
7.  Test using the form's test URL, then publish the workflow and use
    its production form URL. The hosted instance and credentials must
    remain available.

Example request: "Analyse delivery delays, stockout risks and supplier
performance, and recommend appropriate procurement actions."

## Analysis logic and controls

The Python-prepared dataset supplies deterministic delivery and stockout
metrics. The LLM interprets the retrieved record and generates a
six-section management report covering the purchase order, delivery
performance, stockout impact, risk, recommended actions and decision
summary.

  Exception severity   Rule
  -------------------- ---------------------------------------------------
  High                 Calculated stockout days \> 0
  Medium               Delivery delayed, but no calculated stockout days
  Low                  No delivery delay

Cover margin = safety cover days − delay days. Calculated stockout days
= max(0, delay days − safety cover days).

Overall supplier risk is reported as insufficient data because the POC
retrieves only one purchase order. The prompt prohibits invented causes,
unsupported financial losses, assumed currency and treating synthetic
stockouts as observed shortages. Completed deliveries are historical
events. Recommendations require human approval. The HTML report escapes
model-generated HTML before applying limited formatting.

## Test evidence

  ------------------------------------------------------------------------
  Test             Delay (days)       Calculated Expected     Observed
                                   stockout days severity     result
  ------------ ---------------- ---------------- ------------ ------------
  PO 1                        2                0 Medium       Medium

  PO 2                        0                0 Low          Low

  PO 5                       18               14 High         High

  PO 99999                  ---              --- Not          Not-found
                                                 applicable   message
  ------------------------------------------------------------------------

Evidence is stored in `Screenshots/`: prompt refinement (03),
high-severity report (04), medium-severity report (05), low-severity
report (06), invalid-order test (07, if retained), and complete workflow
(08). The reports reflect iterative prompt refinement; they are not all
from an identical final prompt version.

## Monitoring and evaluation

The separate Python evaluation script
`../scripts/evaluate_procurement.py` reuses the exported n8n prompt and
GPT-4o-mini against the processed dataset. LangSmith records traces,
latency, token consumption and estimated costs. The SDK-based experiment
achieved 3/3 correct severity classifications. This is not direct n8n
tracing or proof of full report accuracy. See
`../langsmith/monitoring_documentation.md` and its evidence folder.

## Limitations and Round 2 improvements

-   Historical synthetic data only; no live ERP, inventory availability,
    partial deliveries or confirmed financial impact.
-   Single-order lookup cannot establish overall supplier reliability.
    Add historical supplier aggregation and contextual metrics.
-   LLM reports can still imply unsupported inventory or operational
    outcomes despite prompt safeguards. Move severity and numeric facts
    into deterministic logic and validate generated explanations.
-   Expand evaluation coverage to numerical accuracy, unsupported
    claims, missing inputs and edge cases. Add structured outputs and
    error handling for external service failures.
-   Introduce access controls, audit logging, secure credential
    management and human approval before any operational deployment.

## Reproducibility

The workflow export, processed dataset, test evidence and monitoring
documentation form the POC package. Imported workflows require local
credential configuration. The production form URL is not recorded here
because its exact value has not been verified. Confirm the export
contains no secrets before publishing the repository.
