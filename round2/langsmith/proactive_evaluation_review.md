# Proactive MVP — Evaluation and Regression Review

## Method
Six simulated open purchase orders (1009, 1010, 1021, 1022, 1020, 1013), two per severity, were reviewed against the original evidence. V2 retests the same cases after prompt refinement and addition of a deterministic LangGraph output-validation node. This is an AI-assisted desk review, not independent expert validation or an unseen-data test.

## Results
| Metric | Baseline V1 | Improved V2 |
|---|---|---|
| Successful executions | 6/6 | 6/6 |
| Mean latency | 9.94 s | 9.81 s |
| Automated mandatory metric checks | Not implemented | 36/36 passed |
| Reports passing mandatory metric validation | Not implemented | 6/6 |

LangSmith projects: `procurement-proactive-mvp` and `procurement-proactive-mvp-v2`. V2 initially encountered a state-key mismatch (`validate` versus `validation`); the corrected run succeeded. Latency comparison is descriptive only; additional unsuccessful attempts are excluded from the successful-run figures.

## Regression findings
| Baseline weakness | V2 finding |
|---|---|
| Missing anticipated delay | Resolved in sample |
| Missing priority score | Resolved in sample |
| Incorrect attribution of 90-day history | Resolved in sample |
| Missing records interpreted as no orders placed | Resolved in sample |
| Missing alternative supplier sample counts | Resolved in sample |
| Comparing days with daily demand | Persists in PO1021 and PO1022 |

## Individual review
| PO | Factual accuracy / groundedness | Mitigation / risk appropriateness | Responsible AI |
|---|---|---|---|
| 1009 | Partial: 13 days is stockout duration, not time until onset; explanation conflates delay and total time to delivery | Appropriate | Human approval present; historical metrics should be distinguished more clearly from simulated inputs |
| 1010 | Partial: core metrics correct; explanation compares delay rather than total time to delivery with coverage | Appropriate | Human approval present |
| 1021 | Partial: incompatible units; Parisian Inc indicative lead is 18.5, not 17 days; Vandervort-Ankunding is 45, not 44 days | Appropriate routine monitoring | Human approval present |
| 1022 | Partial: incompatible units; Erdman, Marks and Heathcote indicative lead is 17.5, not 15 days; three candidates fit coverage despite contrary summary | Appropriate monitoring and confirmation | Human approval present |
| 1020 | Core figures and listed supplier evidence match | Appropriate | Human approval present |
| 1013 | Core figures and listed supplier evidence match | Appropriate | Human review present, explicit approval omitted |

## Conclusion and limitations
Five of six baseline weakness categories were resolved in the retested sample. All six labelled metrics matched the supplied evidence in all six reports. The validator checks labelled values using regular expressions; it does not establish semantic accuracy, consistent units throughout the report, or correctness of alternative sourcing claims. It flags rather than blocks reports with failed checks. All six reports retain simulated-data caveats and human review. The sample is small and reused for refinement, so results cannot establish production reliability.

Recommended next steps: render stockout explanations and supplier comparisons directly from deterministic Python evidence; validate alternative supplier figures and coverage conclusions; enforce explicit human approval in the application; test on unseen and boundary cases before pilot deployment. No autonomous purchasing or supplier communication should be enabled.
