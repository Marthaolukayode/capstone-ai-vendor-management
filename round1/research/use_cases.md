# AI Use Cases and Strategic Prioritisation

Target: fictional large DIY retailer inspired by OBI. International sourcing and broad product assortments create a rationale for scalable, consistent procurement decision support (see [sector research](sector_research.md)).

| Use case | Users and business outcome | Fit for large enterprise | Feasibility and priority |
|---|---|---|---|
| 1. AI-Powered Purchase Order Exception Management | Procurement managers receive delay analysis, modelled stockout exposure and recommended actions. | Consistent prioritisation across high order volumes, teams and locations. | High initial feasibility with structured order data; selected for POC. |
| 2. Intelligent Supplier Performance and Risk Assessment | Category and supplier managers review recurring delivery issues and historical KPIs. | Supports consistent supplier reviews across a broad sourcing network. | Requires sufficient historical records and validated aggregation; next enhancement. |
| 3. AI-Powered Supplier Document Processing | Procurement operations extract and validate information from confirmations and supplier documents. | Repetitive documentation across many suppliers offers automation potential. | Requires representative documents, extraction testing and integration; deferred. |

## Selected use case

**AI-Powered Procurement Exception Management and Supplier Risk Assistant** — use case 1 with supplier performance context as a subsequent enhancement. Selected for its direct link to product availability, measurable investigation time, available structured data and manageable initial integration scope. Use case 2 needs broader historical aggregation; use case 3 needs a different dataset. No numerical priority scores are asserted without stakeholder validation.

## Round 1 proof of concept

A user enters a purchase order ID and analysis request. n8n retrieves a matching record from the prepared dataset, handles missing orders and sends valid records to an LLM for a structured report. The assistant explains delay and stockout metrics, classifies order severity and recommends proportional actions. Supplier-wide risk is marked insufficient data when only one order is retrieved. Human review is required. Tableau provides aggregate procurement visibility; LangSmith evaluates the exported prompt/model via a separate Python workflow. See [workflow documentation](../n8n/workflow_documentation.md).

## Initial MVP and success measures

Round 2 proposed scope: one end-to-end capability that produces validated, traceable procurement exception reports with relevant historical supplier context. Deterministic severity rules: high if calculated stockout days exceed zero; medium for delay without calculated stockout; low for no delay. Target at least 95% severity accuracy on a representative labelled set and exact agreement of displayed deterministic metrics with source data. Target five minutes net investigation time saved per useful report, including review; validate through a controlled pilot. No autonomous purchasing, confirmed shortage prediction or enterprise-wide rollout in the initial scope.

See [timeline](../cost_estimation/timeline_estimate.md) and [cost assumptions](../cost_estimation/cost_analysis.md). Selection is provisional until instructor feedback.
