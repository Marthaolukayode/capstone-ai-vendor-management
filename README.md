# Proactive Procurement Risk and Mitigation Assistant

## Project overview

Ironhack AI Consulting & Integration Capstone — Round 1 & Round 2.

An AI-powered procurement decision-support solution that helps procurement managers proactively identify delivery risks, prioritise potential stockouts, assess supplier performance and generate preventive mitigation recommendations.

The scenario represents a fictional large DIY and home-improvement retailer inspired by OBI. No actual OBI operational data or confidential business information is used.

## Try the solution

- [Watch the final MVP demonstration](https://youtu.be/1Fg0zcGASRs)
- [Final presentation — PowerPoint and PDF](round2/presentation/)
- [Tableau Procurement Performance & Supplier Risk Dashboard](https://public.tableau.com/app/profile/martha.olukayode/viz/ProcurementPerformanceSupplierRiskDashboard/ProcurementRiskDashboard)
- [Round 1 n8n Proof of Concept](https://ac-ft-26-10-05.n8n.irn.hk/form/12468cd5-29d0-4a47-8083-ae8ee6eb6cde)

The Streamlit MVP runs locally using the instructions provided below.

The hosted n8n POC depends on the school infrastructure and configured service credentials.
## Project evolution

### Round 1 — Proof of Concept

- Procurement sector research and use-case selection.
- Historical procurement performance analysis using Tableau.
- Reactive purchase order exception analysis using n8n and GPT-4o-mini.
- LangSmith evaluation and monitoring.
- Initial cost and implementation estimates.

### Round 2 — Minimum Viable Product

Following instructor feedback and anonymised procurement practitioner validation, the original use case was retained and expanded into a proactive risk and mitigation assistant.

The MVP provides:

- Proactive monitoring of simulated open purchase orders.
- Automatic prioritisation of the Top 10 critical orders.
- Deterministic risk classification and stockout exposure calculations.
- Historical supplier performance analysis.
- Alternative supplier assessment.
- AI-generated preventive mitigation recommendations.
- Draft supplier communications.
- Downloadable PDF management reports.
- Historical procurement performance analysis.
- Human oversight and automated report validation.

## Dataset

Source: [DatabaseSample supply chain dataset](https://databasesample.com/datasets/supply-chain-dataset-purchase-orders-lead-times-and-stockouts), published under CC0.

| Metric | Value |
|---|---:|
| Historical purchase orders | 840 |
| Suppliers | 12 |
| Items | 30 |
| Historical late delivery rate | 80% |
| Orders with calculated stockouts | 260 |
| Calculated stockout days | 2,517 |
| Simulated open purchase orders | 30 |

The open purchase orders are synthetic scenarios derived from the historical dataset. They are not live ERP records or validated predictions.

## Technology stack

| Technology | Purpose |
|---|---|
| Python and Pandas | Data processing and deterministic business logic |
| Tableau | Historical procurement analytics |
| n8n | Round 1 proof of concept |
| LangGraph | MVP workflow orchestration and validation |
| GPT-4o-mini | Evidence-based recommendations |
| Streamlit | Interactive user interface |
| Plotly and Matplotlib | Data visualisation |
| ReportLab | PDF management reports |
| LangSmith | Evaluation and monitoring |
| GitHub | Version control and documentation |

## Evaluation results

| Evaluation | Result |
|---|---|
| Round 1 baseline | 3/3 correct severity classifications |
| Round 1 unseen evaluation | 29/30 correct classifications (96.67%) |
| Round 2 V2 automated validation | 36/36 required numerical and categorical checks passed |
| Round 2 V2 regression cases | 6/6 passed automated validation |
| Round 2 V2 average execution time | 9.81 seconds |

Round 2 evaluates factual consistency and mitigation quality rather than relying solely on severity classification.

Automated validation does not establish complete narrative accuracy. Qualitative review identified remaining limitations requiring human oversight. The results refer to the tested V2 workflow; subsequent minor prompt refinements were not subjected to the full regression evaluation.

Evaluation evidence is available in `round1/langsmith/` and `round2/langsmith/`.

## Business case

The revised business case assumes a controlled single-desk pilot followed by a hypothetical deployment across ten procurement desks.

| Financial indicator | Base scenario |
|---|---:|
| Initial implementation | €50,830 |
| Monthly operating costs | €2,480 |
| Estimated annual capacity value | €144,000 |
| 12-month ROI | 78.7% |
| 36-month ROI | 208.3% |
| Estimated payback | 5.34 operating months |

These are scenario-based estimates supported by anonymised practitioner input and planning assumptions. Capacity value represents potential employee time savings, not guaranteed cash savings.

See [ROI and risk assessment](round2/roi_risk_assessment.md).

## Governance and compliance

The MVP is designed as a human-supervised procurement decision-support system.

- No autonomous purchasing or supplier sanctions.
- No live ERP integration.
- Synthetic data only.
- Evidence-based recommendations and documented limitations.
- Human approval before operational decisions.
- Preliminary EU AI Act and GDPR assessments.

Documentation:

- [EU AI Act compliance](round2/eu_ai_act_compliance.md)
- [GDPR documentation](round2/gdpr_documentation.md)
- [Strategic implementation plan](round2/strategic_plan.md)

## Local setup

From the repository root using Python and PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Configure your own OpenAI API key in `.env`.

LangSmith credentials are required when enabling tracing. Configure the appropriate project or agent for the evaluation being reproduced. Do not combine conflicting agent and project settings.

Never commit actual credentials.

Launch the MVP:

```powershell
python -m streamlit run round2/mvp/app.py
```

Open the local URL displayed in the terminal.

## Recommended demonstration

1. Open Proactive Risk Monitoring.
2. Review the Top 10 critical purchase orders.
3. Select purchase order 1007.
4. Review potential stockout exposure and supplier performance.
5. Assess alternative suppliers.
6. Generate the AI mitigation plan.
7. Download the PDF management report.
8. Explore Historical Performance Analysis.

## Repository structure

| Location | Contents |
|---|---|
| `round1/research/` | Sector research and use cases |
| `round1/data/` | Raw and processed datasets |
| `round1/dashboard/` | Tableau dashboard and documentation |
| `round1/n8n/` | POC workflow and evidence |
| `round1/langsmith/` | POC evaluation and monitoring |
| `round1/scripts/` | Data preparation and evaluation |
| `round1/cost_estimation/` | Initial cost and timeline estimates |
| `round1/feedback/` | Instructor feedback and KEEP decision |
| `round1/presentation/` | Round 1 presentation |
| `round2/mvp/` | Working Streamlit MVP and supporting evidence |
| `round2/langsmith/` | MVP evaluation and monitoring |
| `round2/` | Business, technical and governance documentation |
| `round2/presentation/` | Final PowerPoint and PDF presentation |
| `round2/mvp/evidence/` | MVP recording link, screenshots and management reports |

## Round 2 deliverables

- [Use case definition](round2/use_case_definition.md)
- [POC documentation](round2/poc_documentation.md)
- [MVP documentation](round2/mvp_documentation.md)
- [Expert validation](round2/expert_validation.md)
- [ROI and risk assessment](round2/roi_risk_assessment.md)
- [EU AI Act compliance](round2/eu_ai_act_compliance.md)
- [GDPR documentation](round2/gdpr_documentation.md)
- [Strategic plan](round2/strategic_plan.md)
- [Round 2 overview](round2/README.md)
- [Final presentation](round2/presentation/)
- [MVP demonstration recording](round2/mvp/evidence/mvp_demo.md)
- [LangSmith evaluation review](round2/langsmith/proactive_evaluation_review.md)

## Limitations and future development

- Synthetic data does not establish actual supplier performance or inventory shortages.
- Recent supplier history is limited by the historical dataset coverage.
- Alternative supplier availability and capacity require independent confirmation.
- AI recommendations require human review.
- Production deployment requires ERP integration, security controls, representative testing and pilot validation.

## Project status

- Round 1 POC: Completed.
- Round 2 MVP: Implemented and locally tested.
- Business and governance documentation: Completed.
- Final capstone presentation: Completed.
- MVP demonstration recording: Completed and accessible.
- Cloud deployment: Outside the current submission scope.

The capstone project is completed. Production deployment remains subject to controlled pilot validation, ERP integration and governance approval.
