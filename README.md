# AI-Powered Procurement Exception Management and Supplier Risk Assistant

## Project overview

Ironhack AI Consulting & Integration Capstone — Round 1.

This proof of concept supports procurement managers in identifying delivery exceptions, assessing simulated stockout exposure and reviewing recommended actions. The scenario represents a fictional large DIY and home-improvement retailer inspired by OBI. It does not use OBI operational data or imply an existing OBI implementation.

## Try the solution

- [Tableau Procurement Performance & Supplier Risk Dashboard](https://public.tableau.com/app/profile/martha.olukayode/viz/ProcurementPerformanceSupplierRiskDashboard/ProcurementRiskDashboard)
- [Live n8n procurement assistant](https://ac-ft-26-10-05.n8n.irn.hk/form/12468cd5-29d0-4a47-8083-ae8ee6eb6cde)
- [LangSmith evaluation experiment](https://eu.smith.langchain.com/o/952ed9c6-1639-42b2-8b55-52bbbf718e59/datasets/ad875e7b-2053-479d-8295-c143af74d5a9/compare?selectedSessions=6ba21602-95ac-472e-a7ac-6d6849d5295c) (workspace access may be required; screenshots are included in the repository).

Enter a purchase order ID and the analysis request: `Analyse delivery delays, stockout risks and supplier performance, and recommend appropriate procurement actions.`

| Purchase order ID | Expected result |
|---|---|
| 1 | Medium severity; 2 days late; 0 calculated stockout days |
| 2 | Low severity; no delay or calculated stockout days |
| 5 | High severity; 18 days late; 14 calculated stockout days |
| 99999 | Purchase order not found; no LLM analysis |

The hosted POC depends on the school n8n instance and configured service credentials. Use synthetic inputs only. Live availability is not guaranteed. The form is a demonstration, not a production procurement system.

## Dataset and dashboard

Source: [DatabaseSample supply chain dataset](https://databasesample.com/datasets/supply-chain-dataset-purchase-orders-lead-times-and-stockouts), synthetic purchase orders, suppliers and items, published under CC0.

The analysis covers 840 purchase orders, 12 suppliers and 30 items. The dashboard presents order volume, late delivery rate (80%), orders with calculated stockouts (260), calculated stockout days (2,517), order value, monthly delivery trends and supplier-level comparisons. Currency is not specified in the source dataset.

## Architecture

Python prepares and enriches the CSV data. Tableau provides descriptive analytics. The n8n form retrieves a matching purchase order from Google Sheets, validates its existence, and uses GPT-4o-mini to generate a decision-support report. Invalid IDs follow a separate error branch. LangSmith monitors a separate Python evaluation harness using the exported n8n prompt and the same model. Procurement managers retain decision authority.

## Evaluation results

The baseline LangSmith experiment achieved 3/3 correct severity classifications (100% on the three selected examples), with 6,134 total tokens and approximately 10.75 seconds mean execution latency. This does not establish general accuracy or validate every report claim. The hosted code evaluator returned HTTP 403; the Python SDK provided a successful alternative. Evidence is available under `round1/langsmith/evidence/`.

## Local setup

From the repository root, using Python and PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Populate `.env` with your own OpenAI and LangSmith credentials. Use the EU LangSmith endpoint and configure an agent in your own workspace if reproducing independently. Never commit `.env`.

```powershell
python round1/scripts/prepare_data.py
python round1/scripts/evaluate_procurement.py
```

The evaluation script expects the processed CSV, exported workflow and a LangSmith dataset named `Procurement Risk Evaluation`. Import `round1/langsmith/procurement_evaluation_dataset.csv` into your workspace, mapping `po_id` to inputs and the remaining fields to reference outputs. Evaluation incurs API usage charges.

To reproduce the n8n workflow, import `round1/n8n/workflow.json`, configure your own Google Sheets and OpenAI credentials, upload the processed CSV to Google Sheets, select the corresponding document and worksheet in the Google Sheets node, and publish the workflow. Use the newly generated form URL.

## Repository structure

| Location | Contents |
|---|---|
| `round1/research/` | Sector research, opportunities, risks and use cases |
| `round1/data/` | Raw and processed data, dataset documentation |
| `round1/dashboard/` | Dashboard documentation and evidence |
| `round1/n8n/` | Workflow export, documentation and test evidence |
| `round1/langsmith/` | Evaluation dataset, monitoring documentation and evidence |
| `round1/scripts/` | Data preparation and evaluation scripts |
| `round1/cost_estimation/` | Cost analysis and implementation timeline |
| `round1/feedback/` | Instructor feedback and decision (pending feedback) |
| `round1/presentation/` | Presentation materials, where applicable |
| `round2/` | Subsequent MVP and strategic deliverables |

## Cost and implementation assumptions

The estimated controlled enterprise pilot requires 12 weeks and €50,830 in one-time implementation costs, with estimated operating costs of €3,180 per month. These are scenario-based estimates, not actual OBI costs or vendor quotations. See the [cost analysis](round1/cost_estimation/cost_analysis.md) and [timeline](round1/cost_estimation/timeline_estimate.md).

## Limitations and next steps

- Historical synthetic data cannot confirm actual inventory shortages, financial losses or causes of delivery delays.
- Single-order exception severity is not overall supplier risk; supplier-level assessment requires historical context.
- LLM recommendations require human review; numerical and factual output validation should be strengthened in Round 2.
- The evaluation sample is small and direct n8n tracing is not implemented.
- No live ERP integration or automated procurement decisions are implemented.
- The Round 2 KEEP/CHANGE decision remains subject to instructor feedback.
