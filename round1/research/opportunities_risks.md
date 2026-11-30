# AI Opportunities and Risks

Scope: fictional large DIY retailer inspired by OBI. See [sector research](sector_research.md) for industry evidence. Benefits below are hypotheses to validate, not achieved outcomes.

## Opportunities

| Opportunity | Business benefit | Measurement |
|---|---|---|
| Purchase order exception management | Faster investigation and consistent prioritisation of delays and modelled stockout exposure | Net investigation time; severity accuracy |
| Supplier performance analysis | Identify recurring delivery issues and support supplier reviews | Agreement with historical supplier KPIs; review preparation time |
| Supplier document processing | Reduce manual entry and document checking | Field extraction accuracy; rework time |

## Risks and mitigation

| Risk | Business impact | Mitigation |
|---|---|---|
| Unsupported AI claims or incorrect recommendations | Misguided procurement actions | Deterministic calculations, source-grounded prompts, output validation and human approval |
| Supplier judgement based on one order | Unfair supplier escalation | Separate order severity from supplier-level risk; require sufficient historical records |
| Poor or missing ERP data | Incorrect priorities | Schema checks, reconciliation, missing-data warnings and no invented values |
| Sensitive commercial or personal data exposure | Confidentiality and privacy harm | Read-only access, least privilege, approved private systems, data minimisation and retention controls |
| Prompt injection or misuse | Unreliable output and possible information disclosure | Treat user inputs and external records as untrusted; restrict tools, validate outputs and test attacks |
| Excessive reliance on automation | Loss of management control | No autonomous purchasing; training and explicit approval before actions |
| Integration and operating costs | Weak return on investment | Limited pilot, monitor latency and cost, validate actual demand and time saved before scaling |
| Synthetic data and model limitations | Misleading performance expectations | Representative acceptance tests and approved real-data pilot; do not treat simulated stockouts as actual shortages |

## Governance and evidence

Current POC uses synthetic data, records execution evidence and requires human review. Three severity test cases passed; this does not establish overall report accuracy. Production controls listed above are proposed, not all implemented. Round 2 will deepen validation, security, GDPR and EU AI Act assessment, ROI and rollout strategy. See [monitoring documentation](../langsmith/monitoring_documentation.md) and [cost analysis](../cost_estimation/cost_analysis.md).
