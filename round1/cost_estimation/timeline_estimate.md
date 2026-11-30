# Round 1 --- Implementation Timeline

## Scope and planning assumptions

A 12-week implementation programme, including a controlled pilot, for a fictional large DIY retailer inspired by OBI. Scope: one procurement team, 10 users, one read-only ERP interface and human-approved recommendations. The existing synthetic-data POC is the starting point, not a production system.

## Implementation roadmap

  -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  Weeks            Phase                      Activities and deliverables                                                                                               Planned hours
  ---------------- -------------------------- ----------------------------------------------------------------------------------------------------------------- ---------------------
  1--2             Discovery and design       Confirm requirements, baseline KPIs, data access, architecture and pilot scope.                                                      80

  3--4             Data and ERP integration   Map fields, establish read-only access, validate data quality and historical supplier metrics.                                      100

  5--6             MVP development            Harden workflows, deterministic exception rules, report validation, access controls and monitoring.                                 100

  7--8             Testing and governance     Integration tests, expanded evaluation dataset, security and privacy review, AI Act assessment and remediation.                      80

  9--10            UAT and training           Procurement acceptance tests, user training, operating procedures and release approval.                                              60

  11--12           Controlled pilot           Limited deployment, monitor quality and usage, measure time savings and decide whether to extend.                                    60

                   **Total**                                                                                                                                                  **480**
  -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

## Milestones and acceptance gates

-   Week 2: Business owner approves requirements and measurable success criteria.
-   Week 4: ERP access and data mapping validated; no write permissions.
-   Week 6: MVP demonstrates end-to-end exception analysis with traceability and human review.
-   Week 8: Security, privacy and AI governance reviews completed; critical defects resolved.
-   Week 10: Procurement owner signs off UAT and training before pilot release.
-   Week 12: Review pilot evidence and decide whether to extend, remediate or stop. A longer observation period may be required before scaling.

## Proposed pilot success criteria

-   At least 95% severity accuracy on an expanded, representative labelled test set; critical high-severity misses require investigation.
-   100% agreement of displayed deterministic delay and stockout calculations with validated source data in acceptance tests.
-   No unsupported factual claims in the reviewed acceptance sample; all recommendations require human approval.
-   Target five minutes net time saved per useful report, including human review, measured against the existing manual process.
-   Monitor latency, cost, errors and adoption; validate capacity for the assumed 5,000 monthly reports before scaling.

These are proposed acceptance targets, not achieved production results. The Round 1 experiment achieved 3/3 severity classifications only.


## Prototype, Pilot and Rollout

| Phase | Timeline | Expected outcome |
|---|---|---|
| Prototype (POC) | Round 1 — completed | Demonstrate technical feasibility using synthetic procurement data. |
| MVP development and preparation | Weeks 1–10 | Develop, integrate, test and validate the solution. |
| Controlled pilot | Weeks 11–12 | Evaluate the solution with 10 procurement users and measure business benefits. |
| Phased rollout | Weeks 13–20 (indicative) | Gradually extend the solution to additional procurement teams, subject to successful pilot results, management approval and security requirements. |

The rollout timeline is a preliminary estimate. Enterprise-wide rollout costs are excluded from the initial EUR 50,830 implementation budget and will be assessed separately based on pilot results, integration complexity and organisational requirements.

## Dependencies and risks

ERP access, representative data, vendor licensing, supported model availability, stakeholder availability and security/privacy approvals are prerequisites. Delays in these dependencies may extend the schedule. Production data must remain in approved private systems; Tableau Public is for synthetic demonstration only. No autonomous purchasing or enterprise-wide rollout is included.

## Alignment with cost estimate

The 480 planned labour hours match [cost_analysis.md](cost_analysis.md): EUR 44,200 labour plus EUR 6,630 contingency, total EUR 50,830. Phase allocations are indicative and assume part-time contributions from several roles (40 combined hours per week on average). The recurring operating budget is EUR 3,180/month; any operating charges during implementation must be accounted for separately if incurred. The 12-week estimate is a planning assumption, not a supplier commitment or the bootcamp submission schedule.
