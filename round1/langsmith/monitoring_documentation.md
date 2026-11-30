# LangSmith Monitoring and Evaluation

## 1. Setup and purpose

LangSmith provides traceability, performance monitoring and automated evaluation for the procurement risk assistant.

- Region: EU (`https://eu.api.smith.langchain.com`)
- Agent: Procurement Risk Assistant POC
- Model: GPT-4o-mini
- Data: synthetic procurement records
- Evaluation script: [evaluate_procurement.py](../scripts/evaluate_procurement.py)

The Python evaluation reproduces the exported n8n prompt using the processed procurement dataset and the same model. It is a separate evaluation harness, not direct tracing of hosted n8n executions.

## 2. Trace monitoring

Three initial Python traces recorded model inputs, outputs, latency, token usage and estimated model costs.

| Purchase order | Latency | Tokens | Estimated cost (USD) |
|---|---:|---:|---:|
| 1 | 9.62 s | 1,960 | 0.0005393 |
| 2 | 9.87 s | 1,872 | 0.0005724 |
| 5 | 13.26 s | 2,034 | 0.0005819 |
| Total | — | 5,866 | 0.0016936 |

These are observed trace estimates, not total production operating costs. Caching and response length can affect costs.

## 3. Evaluation methodology

The [evaluation dataset](procurement_evaluation_dataset.csv) contains three reference cases covering low, medium and high exception severity. A local Python evaluator extracts the severity from each generated report and compares it with the reference label. Matching labels receive 1; incorrect or unparseable labels receive 0.

The hosted code evaluator failed to build with HTTP 403. The failed evaluator was disabled and the experiment was executed through the LangSmith Python SDK instead. The hosted environment restriction remains unresolved.

## 4. Experiment results

Experiment: `procurement-poc-baseline-a43c5a95`

| Purchase order | Expected severity | Score | Latency | Tokens |
|---|---|---:|---:|---:|
| 1 | Medium | 1.00 | 10.11 s | 2,052 |
| 2 | Low | 1.00 | 9.97 s | 2,016 |
| 5 | High | 1.00 | 12.18 s | 2,066 |

- Severity accuracy: 100% (3/3)
- Mean latency: 10.75 seconds
- Total tokens: 6,134 (3,674 input; 2,460 output)

[LangSmith experiment](https://eu.smith.langchain.com/o/952ed9c6-1639-42b2-8b55-52bbbf718e59/datasets/ad875e7b-2053-479d-8295-c143af74d5a9/compare?selectedSessions=6ba21602-95ac-472e-a7ac-6d6849d5295c) (workspace access may be required).

## 5. Transparency and limitations

- Traces expose model inputs, generated outputs and resource consumption for review.
- The three-case experiment validates severity classification only, not overall report accuracy or production readiness.
- Earlier manual reviews identified unsupported inventory-management interpretations despite prompt safeguards.
- Stockout exposure is simulated; actual inventory shortages and financial losses cannot be established from the dataset.
- Overall supplier reliability cannot be determined from a single purchase order.
- Recommendations require human review and approval.
- EU hosting alone does not establish GDPR compliance. Credentials must remain outside version control.

Following instructor feedback, the evaluation was expanded to 30 held-out purchase orders. Round 2 will focus on deterministic severity classification, numerical accuracy, unsupported statements and structured output validation.

## 6. Evidence

- [Tracing overview](evidence/01_tracing_overview.png)
- [Complete PO5 trace](evidence/02_complete_trace_PO5.png)
- [Evaluation dataset](evidence/03_evaluation_dataset.png)
- [Experiment results](evidence/04_evaluation_experiment_results.png)

## 7. Expanded Evaluation Following Instructor Feedback

A balanced held-out dataset of 30 synthetic purchase orders was created, excluding known development cases PO1, PO2 and PO5. Ten records were selected per severity category using a fixed random seed.

The original prompt, model and evaluation logic were retained to ensure comparability.

Experiment: `procurement-poc-unseen-66c8c794`

### Evaluation results

| Metric | Result |
|---|---:|
| Completed executions | 30/30 |
| Correct classifications | 29/30 |
| Severity accuracy | 96.67% |
| High severity accuracy | 100% (10/10) |
| Medium severity accuracy | 90% (9/10) |
| Low severity accuracy | 100% (10/10) |
| Median latency (P50) | 11.59 seconds |
| Total tokens | 59,240 |
| Input tokens | 36,656 |
| Output tokens | 22,584 |
| Average tokens per report | 1,974.67 |
| Estimated uncached model cost | USD 0.01905 |

The expanded evaluation exceeded the proposed severity accuracy target of 95%. Model cost was calculated using the pricing assumptions documented in the cost analysis. Actual billed cost was not verified.

### Error analysis

Purchase Order 147 was incorrectly classified as Low instead of Medium despite the model correctly identifying a one-day delivery delay and zero calculated stockout days.

Manual inspection confirmed an AI classification error rather than an evaluator extraction error. The original evaluation results were preserved without modifying the prompt or evaluator.

### Round 2 improvements

- Calculate exception severity deterministically using Python.
- Use the LLM for explanations and actionable recommendations.
- Introduce structured output validation.
- Incorporate historical supplier performance.
- Validate numerical claims and unsupported statements.
- Evaluate the improved MVP using a fresh held-out dataset.

### Limitations

The expanded evaluation uses synthetic records from the existing dataset. It measures severity classification accuracy only, not overall report accuracy, business effectiveness or production readiness.

### Reproducibility and evidence

- [Dataset preparation script](../scripts/prepare_unseen_evaluation.py)
- [Unseen evaluation script](../scripts/evaluate_unseen_procurement.py)
- [Unseen evaluation dataset](procurement_unseen_evaluation_dataset.csv)
- [Exported evaluation results](procurement_unseen_evaluation_results.csv)
- [LangSmith experiment](https://eu.smith.langchain.com/o/952ed9c6-1639-42b2-8b55-52bbbf718e59/datasets/c7c09ed6-e634-4ee2-b1b8-c0f0ad779215/compare?selectedSessions=1d37ac4a-db80-4aec-a79e-2fa797356837) (workspace access may be required).
- [Unseen evaluation results — Part 1](evidence/05_unseen_evaluation_results_part1.png)
- [Unseen evaluation results — Part 2](evidence/06_unseen_evaluation_results_part2.png)
- [PO147 classification error](evidence/07_severity_classification_error_PO147.png)