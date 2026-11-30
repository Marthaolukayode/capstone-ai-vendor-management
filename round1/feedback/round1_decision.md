# Round 1 Decision

## Feedback summary

- Strong research, clear documentation, a functional POC and transparent cost assumptions.
- The expanded evaluation achieved 96.67% severity accuracy across 30 previously untested synthetic purchase orders. The instructor positively acknowledged the improved evaluation and transparent investigation of the classification error in PO147.
- The enhanced dashboard now communicates AI evaluation results, recommended management actions and expected business value.
- Repository documentation and consistency issues have been addressed.
- The planned procurement interview was positively received as an important next step for validating the business problem and expected time savings.

## Decision

**KEEP — Industry and use case.**

- **Sector:** DIY and home improvement retail.
- **Company size:** Large enterprise.
- **Reference company:** Fictional retailer inspired by OBI.
- **Use case:** AI-Powered Procurement Exception Management and Supplier Risk Assistant.

## Why

Round 1 demonstrated technical feasibility through a working n8n POC, Tableau dashboard and LangSmith evaluation.

The expanded evaluation correctly classified 29 of 30 previously untested synthetic purchase orders, achieving 96.67% severity accuracy and a median analysis time of 11.59 seconds in the Python-based evaluation.

PO147 was incorrectly classified as Low instead of Medium. This finding supports introducing deterministic severity classification and structured output validation in Round 2.

The positive instructor feedback supports retaining the existing use case and evolving the solution from reactive purchase order analysis into proactive procurement decision support.

## If CHANGE: what changes

Not applicable. The industry, company size and use case remain unchanged. The solution's functionality will be enhanced.

## Round 2 focus

### POC improvements

- Automate the identification and prioritisation of critical purchase orders.
- Introduce meaningful exception thresholds to avoid overwhelming procurement managers.
- Incorporate historical supplier performance into individual order reports.
- Use Python for deterministic calculations and severity classification.
- Use AI for evidence-based explanations and actionable recommendations.
- Introduce structured output validation.
- Evaluate the improved MVP using fresh, previously untested cases.
- Refine dashboard insights based on procurement interview findings.

### MVP scope

Develop a working procurement decision-support application that automatically identifies and ranks up to ten critical purchase orders based on calculated stockout exposure and daily demand.

The application will provide delivery performance, historical supplier context, exception severity and AI-generated recommendations for selected orders.

Procurement managers retain responsibility for reviewing and approving all recommended actions.

The MVP will use synthetic historical data to simulate proactive exception management. Live ERP integration, autonomous purchasing and automatic supplier sanctions remain outside the scope.

### Compliance / ROI / strategy priorities

- Conduct the planned procurement interview and analyse findings to validate business assumptions, operational challenges, report volumes and expected time savings.
- Refine the 12-month and 36-month ROI estimates using realistic adoption scenarios.
- Assess operational, technical and AI-related risks and mitigation measures.
- Complete EU AI Act and GDPR assessments.
- Define measurable success criteria, human oversight and monitoring requirements.
- Develop a strategic roadmap covering pilot implementation, evaluation and phased rollout.

## Final status

Round 1 is complete. Instructor feedback has been addressed through expanded evaluation, dashboard enhancements and documentation improvements.

Business validation, further MVP testing and production readiness assessments remain priorities for Round 2.