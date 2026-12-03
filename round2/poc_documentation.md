# Proof of Concept — Round 2

## Existing POC

The Round 1 n8n workflow retrieves a synthetic purchase order using its ID and generates an AI-assisted report covering delivery performance, modelled stockout exposure, exception severity and recommended procurement actions. Unknown order IDs are handled without calling the AI model.

- [Existing workflow export](../round1/n8n/workflow.json)
- [POC documentation and reproduction instructions](../round1/n8n/workflow_documentation.md)
- [LangSmith monitoring and evaluation](../round1/langsmith/monitoring_documentation.md)

The expanded Python-based evaluation achieved 29/30 correct severity classifications (96.67%). The POC remains reactive, requires manual input and lacks aggregated supplier history in individual reports.

## Evolution to MVP

The Round 2 MVP extends the existing POC through automatic critical-order prioritisation, deterministic Python calculations, historical supplier context and one-click AI reporting using LangGraph and Streamlit.

Following the instructor's clarification, the existing POC is retained unchanged because the core use case remains the same. The demonstration recording will cover the working MVP rather than the POC.
