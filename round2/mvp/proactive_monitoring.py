
import json
from pathlib import Path

import pandas as pd
import streamlit as st
import plotly.graph_objects as go

from procurement_logic import (
    load_data,
    prepare_orders,
    get_supplier_history,
    get_supplier_history_90_days,
    get_alternative_suppliers,
)

from proactive_workflow import proactive_workflow
from proactive_pdf_report import create_proactive_pdf
from report_sources import get_data_sources

DATA_PATH = (
    Path(__file__).resolve().parent
    / "open_purchase_orders.csv"
)


def show_proactive_monitoring():

   
    st.markdown("""
        <div style="
            background: linear-gradient(110deg, #0B192C, #17465C);
            padding: 28px;
            border-radius: 12px;
            margin-bottom: 20px;
        ">
            <div style="color:#48D8C8; font-size:13px;
                        font-weight:600; letter-spacing:2px;">
                PROCUREMENT INTELLIGENCE
            </div>
            <h2 style="color:white; margin:10px 0;">
                Proactive Risk & Mitigation
            </h2>
            <p style="color:#CBD5E1; margin:0;">
                Early risk identification | Supplier intelligence |
                AI-powered recommendations
            </p>
        </div>
    """, unsafe_allow_html=True)


    st.info(
        "Simulated open purchase orders derived from the "
        "existing historical procurement dataset. "
        "Anticipated delays are simulated inputs, "
        "not AI predictions."
    )

    data = pd.read_csv(DATA_PATH)
    historical = prepare_orders(load_data())

    st.caption(
        f"Simulation date: {data['simulation_date'].iloc[0]}"
    )

    # 1. Open-order overview

    st.subheader("1. Open Purchase Order Overview")

    
    c1, c2, c3, c4 = st.columns(4)

    def kpi_card(column, label, value, color):
        column.markdown(
            f"""
            <div style="
                background-color: white;
                border-radius: 12px;
                border-top: 5px solid {color};
                padding: 22px;
                box-shadow: 0 3px 10px rgba(0,0,0,0.08);
                min-height: 125px;
            ">
                <div style="color:#64748B; font-size:15px;">
                    {label}
                </div>
                <div style="
                    color:{color};
                    font-size:38px;
                    font-weight:700;
                ">
                    {value}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    kpi_card(c1, "Open Purchase Orders", len(data), "#142D48")
    kpi_card(c2, "High Risk", int((data["severity"] == "High").sum()), "#C93646")
    kpi_card(c3, "Medium Risk", int((data["severity"] == "Medium").sum()), "#B77912")
    kpi_card(c4, "Low Risk", int((data["severity"] == "Low").sum()), "#16845B")


    st.markdown("#### Open Order Risk Distribution")

    risk_counts = data["severity"].value_counts()

    fig = go.Figure(go.Pie(
        labels=["High Risk", "Medium Risk", "Low Risk"],
        values=[
            risk_counts.get("High", 0),
            risk_counts.get("Medium", 0),
            risk_counts.get("Low", 0)
        ],
        hole=0.65,
        marker=dict(colors=["#C93646", "#E9A23B", "#16845B"]),
        textinfo="percent"
    ))

    fig.update_layout(
        height=280,
        margin=dict(t=10, b=10, l=10, r=10),
        paper_bgcolor="rgba(0,0,0,0)",
        legend=dict(orientation="h", y=-0.1),
        annotations=[dict(
            text=f"{len(data)}<br>Open Orders",
            x=0.5, y=0.5,
            font_size=20,
            showarrow=False
        )]
    )

    st.plotly_chart(fig, width="stretch")



    # 2. Risk prioritisation

    st.subheader("2. Proactive Risk Prioritisation")

    risk_filter = st.selectbox(
        "Risk Category",
        ["Top 10 Critical", "High", "Medium", "Low", "All Orders"],
        key="open_risk_filter"
    )

    filtered = data.copy()

    if risk_filter == "Top 10 Critical":
        filtered = filtered[
            filtered["severity"] == "High"
        ].nlargest(10, "priority_score")

    elif risk_filter != "All Orders":
        filtered = filtered[
            filtered["severity"] == risk_filter
        ]

    filtered = filtered.sort_values(
        ["priority_score", "anticipated_delay_days"],
        ascending=False
    )

    st.dataframe(
        filtered[[
            "purchase_order_id",
            "supplier_name",
            "item_label",
            "severity",
            "anticipated_delay_days",
            "potential_stockout_days",
            "priority_score"
        ]].rename(columns={
            "purchase_order_id": "PO ID",
            "supplier_name": "Supplier",
            "item_label": "Item",
            "severity": "Risk",
            "anticipated_delay_days": "Anticipated Delay",
            "potential_stockout_days": "Potential Stockout Days",
            "priority_score": "Priority Score"
        }),
        hide_index=True,
        use_container_width=True
    )

    # 3. Individual open-order investigation

    st.subheader("3. Open Order Investigation")

    selected_po = st.selectbox(
        "Select Open Purchase Order",
        filtered["purchase_order_id"].tolist(),
        index=None,
        placeholder="Choose an open purchase order",
        key="open_po_selection"
    )

    if selected_po is None:
        return

    order = data[
        data["purchase_order_id"] == selected_po
    ].iloc[0]

    a, b, c, d = st.columns(4)

    a.metric("Risk Severity", order["severity"])
    b.metric(
        "Anticipated Delay",
        f"{order['anticipated_delay_days']} days"
    )
    c.metric(
        "Potential Stockout",
        f"{order['potential_stockout_days']} days"
    )
    d.metric("Priority Score", int(order["priority_score"]))

    st.write(f"**Supplier:** {order['supplier_name']}")
    st.write(f"**Item:** {order['item_label']}")
    st.write(f"**Expected Delivery:** {order['expected_delivery_date']}")
    st.write(f"**Anticipated Delivery:** {order['anticipated_delivery_date']}")
    st.write(f"**Inventory Coverage:** {order['inventory_coverage_days']} days")
    st.write(f"**Daily Demand:** {order['daily_demand']} units")

    st.caption(
        "Potential stockout = days until expected delivery "
        "+ anticipated delay - inventory coverage, "
        "with a minimum of zero."
    )

    st.caption(
        f"Source historical PO: "
        f"{order['source_purchase_order_id']}"
    )

    # 4. Historical supplier evidence

    st.subheader("4. Supplier Performance")

    as_of_date = order["simulation_date"]

    history = get_supplier_history(
        historical,
        order["supplier_id"],
        as_of_date
    )

    recent_history = get_supplier_history_90_days(
        historical,
        order["supplier_id"],
        as_of_date
    )

    if history["total_orders"] > 0:

        h1, h2, h3 = st.columns(3)

        h1.metric(
            "Historical Orders",
            history["total_orders"]
        )

        h2.metric(
            "Historical Late Rate",
            f"{history['late_delivery_rate']:.1f}%"
        )

        h3.metric(
            "Average Delay",
            f"{history['average_delay_days']} days"
        )

    else:
        st.warning("Insufficient historical supplier evidence.")

    if recent_history["total_orders"] == 0:
        st.caption(
            "No supplier deliveries recorded in the "
            "90 days preceding the simulation date."
        )

    # 5. Alternative supplier assessment

    st.subheader("5. Potential Alternative Suppliers")

    # Restrict sourcing evidence to the simulation date.
    sourcing_order = order.copy()
    sourcing_order["expected_delivery_date"] = as_of_date

    alternatives = get_alternative_suppliers(
        historical,
        sourcing_order
    )

    if alternatives:

        alternative_table = pd.DataFrame(alternatives)

        alternative_table["indicative_lead_days"] = (
            alternative_table["average_quoted_lead_days"]
            + alternative_table["average_delay_days"]
        )

        alternative_table["within_inventory_coverage"] = (
            alternative_table["indicative_lead_days"]
            <= order["inventory_coverage_days"]
        ).map({True: "Yes", False: "No"})

        st.dataframe(
            alternative_table.drop(columns=["supplier_id"]),
            hide_index=True,
            use_container_width=True
        )

        st.caption(
            "Indicative lead time = historical average quoted "
            "lead time + historical average delay. "
            "This is not a confirmed delivery commitment."
        )

    else:

        alternative_table = pd.DataFrame()
        st.warning("No historical sourcing candidates found.")

    # 6. Preventive AI recommendations

    st.subheader("6. AI Preventive Mitigation Plan")

    if "proactive_reports" not in st.session_state:
        st.session_state.proactive_reports = {}

    if st.button(
        "Generate Preventive Mitigation Plan",
        type="primary"
    ):

        evidence = {
            "simulated_open_order": json.loads(order.to_json()),
            "supplier_history": history,
            "supplier_history_90_days": recent_history,
            "alternative_suppliers": json.loads(
                alternative_table.to_json(orient="records")
            )
        }

        with st.spinner("Generating preventive recommendations..."):

            try:
                result = proactive_workflow.invoke({
                    "evidence": evidence
                })

                st.session_state.proactive_reports[selected_po] = (
                    result["report"]
                )

            except Exception:
                st.error(
                    "Unable to generate the report. "
                    "Check the API connection."
                )

    if selected_po in st.session_state.proactive_reports:

        report = st.session_state.proactive_reports[selected_po]

        st.warning(
            "AI-generated recommendations require human review."
        )

        st.markdown(report)

        # Include data provenance
        full_report = report + "\n\n" + get_data_sources(order)

        # Generate PDF report
        pdf_bytes = create_proactive_pdf(
            order,
            history,
            recent_history,
            alternative_table,
            report
        )

        st.subheader("Download Management Report")

        col1, col2 = st.columns(2)

        with col1:
            st.download_button(
                "Download PDF Report",
                data=pdf_bytes,
                file_name=f"proactive_report_PO{selected_po}.pdf",
                mime="application/pdf"
            )

        with col2:
            st.download_button(
                "Download Markdown Report",
                data=full_report,
                file_name=f"proactive_report_PO{selected_po}.md",
                mime="text/markdown"
            )
