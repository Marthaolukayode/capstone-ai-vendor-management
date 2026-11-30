# Round 1 Decision — Provisional KEEP

## Decision

**KEEP (provisional, subject to teaching staff feedback).**

- Sector: DIY and home improvement retail.
- Company size: Large enterprise, using OBI as a reference for a fictional retailer.
- Use case: AI-Powered Procurement Exception Management and Supplier Risk Assistant.

## Rationale

- The synthetic dataset supports delivery-delay and modelled stockout analysis.
- The Tableau dashboard provides visibility into procurement exceptions.
- The n8n POC demonstrates purchase-order analysis and human-reviewed recommendations.
- LangSmith evaluation correctly classified severity in three of three test cases. This is limited evidence, not proof of overall report accuracy.
- Preliminary cost and timeline estimates provide a basis for further feasibility assessment.

## Teaching staff and class feedback

Pending. Add 3–5 bullets summarising actual feedback after the review, then confirm or revise the decision. No feedback is assumed or invented.

## Round 2 priorities

- Incorporate aggregated historical supplier performance into individual order analysis.
- Calculate exception severity and stockout exposure deterministically and validate AI-generated reports against source data.
- Evaluate accuracy, unsupported claims, latency and cost using a broader test dataset.
- Refine the ROI and risk assessment, EU AI Act and GDPR documentation, and strategic deployment plan.

## Proposed MVP scope

A working decision-support application that accepts a purchase order ID, retrieves the order and relevant supplier history, calculates exception metrics, and generates evidence-based recommendations for procurement managers. Include input validation, monitoring and human review.

Use synthetic data only. No autonomous purchasing, supplier sanctions, live ERP write-back or claims of confirmed stock shortages. The implementation approach and success thresholds will be refined after instructor feedback.
