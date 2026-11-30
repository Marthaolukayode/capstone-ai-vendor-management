# Round 1 --- Cost Analysis

## Scope and assumptions

Controlled pilot for a fictional large DIY retailer inspired by OBI; one
procurement team, one ERP read-only interface, 10 users and 5,000 report
requests per month. No autonomous purchasing. Existing ERP and corporate
BI licences assumed available. All budgets are planning estimates,
excluding VAT, not actual OBI expenditure.

  -----------------------------------------------------------------------
  Assumption                                                     Baseline
  ------------------------------ ----------------------------------------
  Pilot users                                                          10

  Monthly reports                                                   5,000

  Productive months per                                                12
  operating year                 

  Planning exchange rate                    USD 1 = EUR 0.95 (assumption)

  Contingency                                15% of implementation labour

  Loaded procurement staff                                         EUR 45
  hourly cost                    

  Net time saved per report,                      5 minutes (unvalidated)
  including human review         
  -----------------------------------------------------------------------

## POC evidence and model cost

The local LangSmith experiment completed 3/3 severity tests
successfully, with 3,674 input and 2,460 output tokens (6,134 total).
Average elapsed time from the three displayed runs was 10.75 seconds.
This is not a production performance guarantee.

GPT-4o-mini reference rates: USD 0.15 per million uncached input tokens
and USD 0.60 per million output tokens. The three experiment runs
therefore have an estimated uncached model cost of USD 0.0020271, or USD
0.0006757 per report. At 5,000 reports per month this is approximately
USD 3.38 (EUR 3.21), excluding retries, additional context, other calls
and platform fees. Budget EUR 50/month for model usage to allow these
variations and model replacement. The model documentation flags
GPT-4o-mini as deprecated; verify availability and benchmark a supported
replacement before deployment. Actual POC billing and total development
time were not recorded. Educational n8n access, Tableau Public and
LangSmith developer access are not production cost benchmarks.

## One-time implementation budget

  Activity / role                                      Hours   EUR/hour          EUR
  -------------------------------------------------- ------- ---------- ------------
  AI consultant / requirements and solution design        80        100        8,000
  AI developer / workflow, validation and testing        160         95       15,200
  ERP integration / data engineer                        100        105       10,500
  Procurement SME / acceptance and training               60         45        2,700
  Security, privacy and governance review                 40        110        4,400
  Project coordination and rollout                        40         85        3,400
  Labour subtotal                                        480                  44,200
  Contingency (15%)                                                            6,630
  **Total implementation**                                                **50,830**

Hours and rates are assumed blended internal/external costs, not
supplier quotations. Scope includes pilot integration, testing, training
and initial production hardening, not an enterprise-wide rollout.

## Recurring operating budget

  Component                                               EUR/month     EUR/year
  ----------------------------------------------------- ----------- ------------
  n8n workflow platform allowance                               700        8,400
  OpenAI API allowance                                           50          600
  LangSmith monitoring allowance                                250        3,000
  EU hosting, database, backups and security                    300        3,600
  Maintenance and support (16 h x EUR 95)                     1,520       18,240
  Procurement quality review (8 h x EUR 45)                     360        4,320
  Incremental BI licences (existing licences assumed)             0            0
  **Total**                                               **3,180**   **38,160**

The quality review allocation is for periodic audit and monitoring,
separate from per-report human review already reflected in net time
savings. n8n and LangSmith allocations are provisional, not verified
enterprise quotes. LangSmith Plus lists USD 39/seat/month and 10,000
included base traces; enterprise controls have custom pricing. Confirm
trace volume, retention, security and licensing with vendors; replace
allowances with quotes before approval. Tableau Public must not host
confidential enterprise data; private corporate BI is required. Hosting
allowance assumes separate application/data infrastructure, not
duplicate workflow hosting.

## Business case indication

-   Implementation plus 12 operating months: EUR 88,990.
-   Implementation plus 36 operating months (constant prices): EUR
    165,310.
-   Potential annual capacity value: 5,000 x 12 x 5/60 x EUR 45 = EUR
    225,000 at full assumed usage.
-   Operating break-even: EUR 3,180 / EUR 3.75 = 848 useful reports per
    month.
-   Break-even including implementation spread over 12 operating months:
    approximately 1,978 useful reports per month.

Capacity value is not guaranteed cash savings. Validate report volumes,
adoption, actual investigation time, human review burden and overlap
with existing ERP functionality during the pilot. No savings from
avoided stockouts are included because the dataset is synthetic. Full
12/36-month ROI and adoption scenarios belong in Round 2. Operating
months start after implementation; calendar-year cash flow will differ.

## References and evidence

Public pricing references checked 30 November 2026:

-   [OpenAI GPT-4o-mini model and
    pricing](https://developers.openai.com/api/docs/models/gpt-4o-mini)
-   [LangSmith pricing](https://www.langchain.com/pricing)
-   [n8n pricing --- quotation to be confirmed](https://n8n.io/pricing/)
-   [Experiment
    evidence](../langsmith/evidence/04_evaluation_experiment_results.png)
-   [Monitoring documentation](../langsmith/monitoring_documentation.md)

Decision gate: confirm enterprise licensing, supported model, ERP
access, data protection requirements and pilot benefits before
committing production expenditure.
