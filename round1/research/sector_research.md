# Sector Research — DIY and Home Improvement Retail

## Company profile

The project targets a fictional large European DIY retailer inspired by OBI, not OBI itself. OBI is a useful scale reference: its official corporate press page reports approximately 40,000 employees, more than 660 locations in ten countries and EUR 8.2 billion revenue in FY2025 [1]. Its sourcing organisation coordinates international purchasing, distribution and purchasing quality [2]. Its 2024 sustainability report describes an assortment exceeding 250,000 products across channels [3]. This scale supports classifying the reference business as a large enterprise.

## Business problem and evidence

Procurement teams must prioritise delayed deliveries, assess inventory exposure and investigate supplier reliability across many products and locations. A plausible challenge is time-consuming manual investigation across order and supplier records; this is a project hypothesis, not a verified description of OBI's internal processes.

| External evidence (real, published) | Relevance |
|---|---|
| Deloitte's 2025 retail holiday buyer survey: 78% concerned about securing inventory and 76% concerned about supplier reliability [4]. | Product availability and reliable sourcing matter to retail buyers. |
| DP World, August 2026: 95% of 100 surveyed US/Canadian retail supply chain decision-makers considered disruption a critical business issue [5]. | Supports prioritising exceptions and resilience; not a European DIY-specific benchmark. |
| OBI's international sourcing footprint and large assortment [1–3]. | Illustrates the scale and coordination requirements of the reference enterprise. |

## Dataset and analytical findings

Source: [DatabaseSample — Supply Chain Dataset: Purchase Orders, Lead Times and Stockouts](https://databasesample.com/datasets/supply-chain-dataset-purchase-orders-lead-times-and-stockouts) [6]. Publicly available synthetic historical records, not OBI transactions. The project uses 840 purchase orders, 12 suppliers and 30 items. Project dashboard results:

| Metric | Synthetic result |
|---|---:|
| Purchase orders | 840 |
| Delayed orders | 672 (80%) |
| On-time delivery rate | 20% |
| Orders with calculated stockout exposure | 260 (31.0%) |
| Total calculated stockout days | 2,517 |
| Total order value (currency unspecified) | 15,424,478.90 |

These figures demonstrate analytical feasibility, not actual industry rates or losses. The dataset models stockout exposure as max(0, delay days minus safety cover days). It cannot establish actual inventory shortages, missed sales or causes of delay. Historical orders do not represent live outstanding orders. See [dashboard documentation](../dashboard/dashboard_documentation.md).

## Proposed business response

The Round 2 MVP combines deterministic procurement calculations with AI-generated explanations and preventive mitigation recommendations.

The implemented solution includes proactive monitoring, automatic prioritisation of critical purchase orders, historical supplier performance analysis, alternative supplier assessment and management reporting.

Procurement managers retain final approval authority.

The revised implementation strategy proposes a controlled single-desk pilot, followed by conditional expansion across ten procurement desks. The updated business case assumes a potential net saving of ten minutes per assisted exception, subject to pilot validation.

See [Strategic implementation plan](../../round2/strategic_plan.md) and [ROI and risk assessment](../../round2/roi_risk_assessment.md).

## Primary Research — Round 2

Following instructor feedback, an anonymised procurement practitioner interview was completed to assess the identified business challenges and potential benefits of the proposed AI solution.

The interview covered:

- Current procurement processes and operational challenges.
- Identification and prioritisation of delivery exceptions.
- Average investigation time per procurement exception.
- Purchase order volumes and manual workload.
- Existing ERP capabilities and potential functionality gaps.
- Expected AI benefits, adoption requirements and risks.

The findings informed the final MVP requirements, proactive risk prioritisation, supplier performance reporting, mitigation recommendations and revised ROI assumptions.

**Status:** Completed.

The findings represent individual practitioner insights rather than independently verified company-wide operational data. No confidential business information or personal data is published.

See [Expert validation](../../round2/expert_validation.md).



## Sources

1. [OBI official press page — company figures](https://www.obi.de/corporate/en/press), FY2025 figures.
2. [OBI Group Sourcing — About us](https://www.obisourcing.de/en/about-us/).
3. [OBI Interim Sustainability Report 2024](https://imgix.obi.de/api/disc/cms/public/dam/DECorporate/nachhaltigkeitsbericht/Interim-Report-Sustainability.pdf).
4. [Deloitte — 2025 Retail Holiday Buyer Survey](https://www.deloitte.com/us/en/insights/industry/retail-distribution/holiday-retail-buyers-survey-strategies.html).
5. [DP World — Retail supply chain disruption research, 11 August 2026](https://www.dpworld.com/en/news/usa/retail-supply-chain-leaders-disruption-critical-issue).
6. DatabaseSample dataset linked above; dataset characteristics and project results taken from the project's documented analysis. Public industry sources consulted 30 November 2026. Surveys are directional evidence, not proof of OBI-specific issues.
