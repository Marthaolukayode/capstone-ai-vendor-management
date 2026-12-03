# ROI and Risk Assessment

## 1. Scope and assumptions

The Proactive Procurement Risk and Mitigation Assistant is a decision-support MVP for a fictional large DIY retailer. A single buying desk is proposed for the pilot, followed by a hypothetical ten-desk production rollout. No actual OBI operational data or realised savings are claimed.

| Assumption | Value | Basis |
|---|---:|---|
| Active PO lines per desk/month | 2,250 | Midpoint of practitioner estimate of 1,500–3,000+ |
| Manual intervention rate | 12.5% | Midpoint of practitioner estimate of 10–15% |
| Net minutes saved per assisted investigation | 10 | Lower end of practitioner estimate of 10–15 minutes; unvalidated |
| Loaded hourly employee cost | €45 | Round 1 planning assumption |
| Working days/month | 20 | Planning assumption |
| Production buying desks | 10 | Agreed hypothetical rollout, not verified company structure |
| Daily review capacity per desk | 10 | Proposed top-10 queue |
| Adoption | 80% | Base-case target |

Source: anonymised practitioner feedback (expert_validation.md) and Round 1 cost estimates. A single practitioner estimate is not representative evidence. PO lines are not necessarily unique purchase orders; the model assumes sufficient distinct actionable cases to fill each desk's queue without duplicate investigations. This must be validated during the pilot. The current MVP has a single simulated queue, not ten production queues.

## 2. Estimated costs

| Implementation resource | Cost |
|---|---:|
| AI consultant (80h × €100) | €8,000 |
| AI developer (160h × €95) | €15,200 |
| ERP engineer (100h × €105) | €10,500 |
| Procurement SME (60h × €45) | €2,700 |
| Security and governance (40h × €110) | €4,400 |
| Coordination (40h × €85) | €3,400 |
| Subtotal | €44,200 |
| Contingency (15%) | €6,630 |
| **Initial investment** | **€50,830** |

| Monthly operating expense | Cost |
|---|---:|
| LLM API budget | €50 |
| LangSmith monitoring | €250 |
| Cloud hosting | €300 |
| Maintenance and support | €1,520 |
| Procurement quality assurance | €360 |
| **Total** | **€2,480** |

The Round 1 implementation budget is retained provisionally. The €700/month n8n allowance is removed because the production design uses Python/LangGraph/Streamlit. Existing ERP/BI licences are assumed available. Costs are planning allowances, not current vendor quotations; validate hosting, security, integration, multi-desk access, monitoring and rollout requirements before approval. Additional rollout costs, taxes, financing and inflation are excluded. The small synthetic evaluation does not establish production API costs.

## 3. Quantified benefits and ROI

Monthly addressable PO lines = 2,250 × 10 × 12.5% = 2,812.5 (expected volume, not an actual count).

Maximum monthly review capacity = 10 desks × 20 days × 10 cases = 2,000.

Base assisted reviews = min(addressable volume, capacity) × 80% = 1,600.

Monthly hours released = 1,600 × 10 / 60 = 266.67 hours.

Monthly capacity value = 266.67 × €45 = €12,000 (using unrounded hours).

ROI = (cumulative benefit − cumulative cost) / cumulative cost × 100.

| Metric | 12 operating months | 36 operating months |
|---|---:|---:|
| Implementation | €50,830 | €50,830 |
| Operating cost | €29,760 | €89,280 |
| Total cost | €80,590 | €140,110 |
| Capacity value | €144,000 | €432,000 |
| Net economic benefit | €63,410 | €291,890 |
| ROI | 78.7% | 208.3% |

Base payback = €50,830 / (€12,000 − €2,480) = 5.34 operating months (during month 6). Operating break-even requires 331 assisted reviews/month at €7.50 capacity value per review, rounded up. Recovering implementation within 12 operating months requires 896 assisted reviews/month, rounded up.

| Scenario | Conservative | Base | Optimistic |
|---|---:|---:|---:|
| Adoption | 50% | 80% | 90% |
| Net minutes saved | 5 | 10 | 15 |
| Monthly assisted reviews | 1,000 | 1,600 | 1,800 |
| Annual capacity value | €45,000 | €144,000 | €243,000 |
| 12-month ROI | −44.2% | 78.7% | 201.5% |
| 36-month ROI | −3.6% | 208.3% | 420.3% |
| Payback (operating months) | 40.02 | 5.34 | 2.86 |

These are undiscounted economic projections at steady-state production, not cash-flow forecasts. Implementation, pilot and phased adoption extend calendar payback. Released employee capacity is not automatic cash savings; no avoided stockout, freight or sales-loss benefits are monetised. At one desk, the base case releases approximately 26.67 hours/month (€1,200 capacity value), insufficient to cover the full production operating budget. Pilot approval should therefore be based on learning and validation rather than immediate financial return.

## 4. Risk assessment

Likelihood (L) and impact (I) are provisional scores from 1 (low) to 5 (very high). Score = L × I; 1–4 low, 5–9 moderate, 10–15 high, 16–25 critical. Ratings are qualitative planning judgments, not measured probabilities.

| Risk/category | L | I | Score | Mitigation | Owner |
|---|---:|---:|---:|---|---|
| Unsupported AI interpretations or incorrect supplier figures / technical | 4 | 4 | 16 | Deterministic metric checks, structured supplier facts, human review and regression tests; block unsafe recommendations in production | AI lead |
| Stale or incomplete ERP/inventory data / operational | 4 | 5 | 20 | Freshness checks, reconciliation, missing-data warnings, suspend recommendations when critical data is unavailable | ERP/data owner |
| Confidential or personal data disclosure / regulatory | 3 | 5 | 15 | Data minimisation, access controls, approved processors, retention limits, transfer assessment and DPIA screening | DPO/security |
| Incorrect AI Act classification or inadequate oversight / regulatory | 2 | 4 | 8 | Confirm intended purpose and classification, document changes, train users and review obligations before deployment | Compliance lead |
| Automation bias or unfair supplier treatment / ethical | 3 | 4 | 12 | Show sample sizes and comparable evidence, prohibit automatic supplier exclusion, require buyer approval | Procurement lead |
| API outage or model changes / technical | 3 | 4 | 12 | Timeouts, fallback deterministic queue, version control, monitoring and revalidation | IT operations |
| Low adoption or unrealised time savings / operational | 3 | 4 | 12 | Pilot with timed investigations, user feedback, training and adoption gates | Product owner |
| Unauthorised actions or malicious input / security | 3 | 5 | 15 | Read-only ERP integration, input validation, least privilege, secret management and no automatic communication | Security lead |
| Duplicate cases or incorrect scaling assumptions / financial | 3 | 4 | 12 | Deduplicate PO/line cases, measure actionable volume by desk, revise business case before scaling | Finance/procurement |

## 5. Evidence and pilot decision gates

The V2 regression test achieved six successful executions, 36/36 mandatory metric checks and 9.81 seconds mean latency. This is a small reused synthetic sample, not production validation. Remaining errors include unit comparisons, alternative supplier lead times and coverage interpretations; the current validator does not check all narrative claims or prevent report delivery.

Before rollout: validate distinct actionable cases and net time savings against manual investigation; target 10 minutes net savings and 80% adoption; require correct deterministic metrics and no material unsupported claims in reviewed pilot reports; validate supplier figures and coverage logic; confirm human approval, security, data quality and compliance controls. Monitor actual operating costs and recalculate ROI. Do not scale if material accuracy or governance failures remain unresolved.

Supporting evidence: [MVP documentation](mvp_documentation.md), [evaluation review](langsmith/proactive_evaluation_review.md), [Round 1 cost analysis](../round1/cost_estimation/cost_analysis.md), [expert validation](expert_validation.md).
