# Proactive Procurement Risk and Mitigation Assistant — MVP

## 1. Purpose and scope
The MVP supports procurement managers in a fictional large DIY retailer by prioritising open purchase orders with potential stockout exposure and generating evidence-based mitigation reports. It extends the reactive Round 1 n8n POC into a proactive decision-support application. It does not connect to a live ERP or execute purchasing decisions.

## 2. Functionality
- Proactive monitoring: automatically ranks the ten highest-priority critical orders; users can filter by severity and select an order for investigation.
- Historical analysis: reviews completed orders and supplier performance, including preceding 90-day history where available.
- Alternative sourcing: compares same-item supplier history, indicative lead times, inventory coverage and evidence strength.
- AI mitigation: generates risk explanations, preventive actions, responsible roles, suggested timeframes and draft supplier communication where justified.
- Management reporting: supplier performance visualisations and downloadable PDF/Markdown reports with data provenance.

## 3. Architecture
```mermaid
flowchart TD
    A[Historical CSV and simulated open orders] --> B[Python business rules]
    B --> C[Streamlit risk monitoring and order selection]
    C --> D[LangGraph: validate evidence]
    D --> E[GPT-4o-mini: generate mitigation plan]
    E --> F[Python: validate report metrics]
    F --> G[Management report and validation warning if needed]
    G --> H[Human review and approval]
    D -. Evaluation tracing .-> I[LangSmith EU]
    E -. Evaluation tracing .-> I
    F -. Evaluation tracing .-> I
```
Python calculates severity, exposure and priority independently of the LLM. LangGraph orchestrates the proactive workflow. Streamlit provides the interface; Plotly and Matplotlib support charts, and ReportLab generates PDFs. The historical analysis workflow remains available separately.

## 4. Data and business rules
Source: [DatabaseSample supply chain dataset](https://databasesample.com/datasets/supply-chain-dataset-purchase-orders-lead-times-and-stockouts), synthetic public dataset (CC0), containing 840 historical orders, 12 suppliers and 30 items. The MVP uses 30 rule-based simulated open orders derived from this dataset, with a fixed simulation date of 2 December 2026 and ten orders per severity. Anticipated delays are simulated inputs, not forecasts.

- Potential stockout days = max(0, days until due + anticipated delay − inventory coverage days).
- High: potential stockout days > 0; Medium: anticipated delay > 0 without stockout exposure; Low: no anticipated delay.
- Priority score = potential stockout days × daily demand (indicative units of demand exposed, not actual lost sales).
- Indicative alternative lead time = historical average quoted lead time + historical average delay. Coverage fit compares this duration with inventory coverage days. Historical performance does not establish future capacity or availability.
- Supplier history uses completed records before the relevant cutoff. Missing recent records mean insufficient evidence, not absence of orders.

## 5. Installation and execution
From the repository root, using Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```
Create a local `.env` using `.env.example`. Configure `OPENAI_API_KEY`; for evaluation tracing configure `LANGSMITH_API_KEY`, `LANGSMITH_TRACING=true` and `LANGSMITH_ENDPOINT=https://eu.api.smith.langchain.com`. Do not commit credentials. Avoid setting the Round 1 agent ID/environment simultaneously with the Round 2 tracing project.

Dependencies include pandas, python-dotenv, langchain-openai, langgraph, langsmith, streamlit, plotly, reportlab and matplotlib. All required dependencies are listed in the root requirements.txt file. The MVP was successfully tested locally using Python 3.11.4.

```powershell
python -m streamlit run round2/mvp/app.py
```
Select **Proactive Risk Monitoring**, choose a purchase order, generate the mitigation report and download the PDF or Markdown output. The historical workspace is also accessible via the sidebar. The generated open-order CSV is included; regenerate only if needed using `python round2/mvp/generate_open_orders.py`.

## 6. Testing and evaluation
Run business-logic tests with `python round2/mvp/test_procurement.py`. Six initial business-logic checks passed; alternative supplier exclusion was subsequently checked. Run the proactive regression evaluation with `python round2/mvp/evaluate_proactive_workflow.py` (requires API credentials; writes evaluation CSV/JSON and incurs model usage).

| Metric | Baseline V1 | Improved V2 |
|---|---:|---:|
| Successful executions | 6/6 | 6/6 |
| Mean latency | 9.94 s | 9.81 s |
| Automated mandatory metric checks | Not implemented | 36/36 passed |
| Reports passing metric validation | Not implemented | 6/6 |

V2 strengthens the prompt and adds a deterministic validation node checking six labelled risk metrics. Failed checks append a warning rather than block the report. Five of six baseline weakness categories were resolved in the same six-case regression sample. This is not independent expert validation or evidence of production-level accuracy. See [evaluation review](langsmith/proactive_evaluation_review.md) for residual errors and methodology.
Subsequent minor prompt refinements addressed the distinction between potential stockout duration and stockout onset. These refinements were not subjected to the full regression evaluation. The reported evaluation results therefore refer to the tested V2 workflow.

## 7. Governance and limitations
The MVP is advisory and uses synthetic data only. Procurement staff must verify recommendations, supplier capacity, contractual terms and any proposed communications before acting. No automated order changes, supplier selection or messages are executed. The validator does not guarantee semantic accuracy: unit comparisons, stockout explanations and alternative supplier figures can still be incorrect. Recent supplier evidence is unavailable in the simulated open-order sample because the historical dataset predates the simulation. No live inventory, demand forecast, promotion, ERP integration or financial loss validation is provided. Production deployment requires unseen-case testing, stronger deterministic report generation, access controls and a controlled pilot.

## 8. Repository and evidence
- [Streamlit application](mvp/app.py), [business logic](mvp/procurement_logic.py), [proactive workspace](mvp/proactive_monitoring.py), [LangGraph workflow](mvp/proactive_workflow.py).
- [Simulated orders](mvp/open_purchase_orders.csv), [simulation generator](mvp/generate_open_orders.py), [evaluation script](mvp/evaluate_proactive_workflow.py).
- [MVP screenshots and sample management reports](mvp/evidence/).
- [Baseline review](langsmith/proactive_evaluation_baseline.md), [final evaluation review](langsmith/proactive_evaluation_review.md), [V2 results](langsmith/proactive_evaluation_results.csv), [evaluation dataset](langsmith/proactive_evaluation_dataset.json), [monitoring screenshots](langsmith/evidence/).
- LangSmith projects: `procurement-proactive-mvp` (baseline) and `procurement-proactive-mvp-v2` (regression).
- [Round 1 POC documentation](poc_documentation.md) and [use case definition](use_case_definition.md).

## 9. Final demonstration and submission status

The MVP was implemented, locally tested and demonstrated during the final capstone presentation on 4 December 2026.

- [Final MVP demonstration recording](https://youtu.be/1Fg0zcGASRs)
- [Demonstration documentation](mvp/evidence/mvp_demo.md)
- [Final presentation — PowerPoint and PDF](presentation/)

The recording is accessible via an unlisted YouTube link.

The application runs locally using Streamlit. Cloud deployment is outside the current submission scope. Installation in a separate clean environment has not been independently verified.

MVP development, documentation, evaluation and presentation are completed.
