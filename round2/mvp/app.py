
import pandas as pd
import streamlit as st
import plotly.graph_objects as go

from procurement_logic import (
    load_data,
    prepare_orders,
    get_critical_orders,
    get_supplier_history,
    get_supplier_history_90_days,
    get_alternative_suppliers,
)
from ai_workflow import workflow
from pdf_report import create_pdf_report
from proactive_monitoring import show_proactive_monitoring


st.set_page_config(
    page_title="Procurement Risk Assistant",
    page_icon="📊",
    layout="wide",
)

st.title("AI-Powered Procurement Risk Assistant")

st.caption(
    "Intelligent procurement exception management "
    "and supplier performance analysis"
)
# Application navigation

view = st.sidebar.radio(
    "Procurement Workspace",
    [
        "Proactive Risk Monitoring",
        "Historical Performance Analysis"
    ]
)

if view == "Proactive Risk Monitoring":
    show_proactive_monitoring()
    st.stop()
st.info(
    "Historical simulation using synthetic procurement data. "
    "All AI recommendations require human review."
)


@st.cache_data
def get_data():
    return prepare_orders(load_data())


try:
    data = get_data()
except Exception:
    st.error("Unable to load the procurement dataset.")
    st.stop()


# 1. Procurement overview

st.header("1. Procurement Overview")

high_count = int((data["severity"] == "High").sum())
medium_count = int((data["severity"] == "Medium").sum())
low_count = int((data["severity"] == "Low").sum())

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("Total Purchase Orders", len(data))
c2.metric(
    "Late Delivery Rate",
    f"{(data['delay_days'] > 0).mean() * 100:.1f}%",
)
c3.metric("🔴 High Severity", high_count)
c4.metric("🟠 Medium Severity", medium_count)
c5.metric("🟢 Low Severity", low_count)

st.metric(
    "Total Modelled Stockout Days",
    int(data["stockout_days"].sum()),
)


# Severity visualisation

st.subheader("Purchase Order Severity Distribution")

for severity, count, colour in [
    ("High", high_count, "#DC3545"),
    ("Medium", medium_count, "#F59E0B"),
    ("Low", low_count, "#28A745"),
]:
    percentage = count / len(data) * 100

    st.markdown(
        f"""
        <div style="margin-bottom:14px;">
            <div style="display:flex;
                        justify-content:space-between;">
                <b>{severity}</b>
                <span>{count} orders ({percentage:.1f}%)</span>
            </div>
            <div style="background:#80808033;
                        border-radius:6px;
                        height:20px;">
                <div style="background:{colour};
                            width:{percentage}%;
                            height:20px;
                            border-radius:6px;">
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# 2. Purchase order prioritisation and filters

st.header("2. Purchase Order Prioritisation")

f1, f2, f3 = st.columns(3)

with f1:
    severity_filter = st.selectbox(
        "Purchase Order View",
        [
            "Top 10 Critical",
            "High",
            "Medium",
            "Low",
            "All Orders",
        ],
    )

with f2:
    supplier_filter = st.selectbox(
        "Filter by Supplier",
        ["All Suppliers"]
        + sorted(data["supplier_name"].unique().tolist()),
    )

with f3:
    po_search = st.text_input(
        "Search Purchase Order ID",
        placeholder="Optional, e.g. 445",
    )


filtered = data.copy()

if supplier_filter != "All Suppliers":
    filtered = filtered[
        filtered["supplier_name"] == supplier_filter
    ]

if po_search.strip():
    if not po_search.strip().isdigit():
        st.warning("Enter a valid numeric purchase order ID.")
        st.stop()

    filtered = filtered[
        filtered["purchase_order_id"] == int(po_search.strip())
    ]

    st.caption(
        "PO search overrides the severity filter "
        "but retains the supplier filter."
    )

elif severity_filter == "Top 10 Critical":
    filtered = get_critical_orders(filtered, limit=10)

elif severity_filter != "All Orders":
    filtered = filtered[
        filtered["severity"] == severity_filter
    ]


# Apply severity-specific prioritisation

filtered = filtered.copy()

filtered["severity_rank"] = filtered["severity"].map(
    {"High": 0, "Medium": 1, "Low": 2}
)

filtered = filtered.sort_values(
    by=[
        "severity_rank",
        "priority_score",
        "delay_days",
        "actual_delivery_date",
        "purchase_order_id",
    ],
    ascending=[True, False, False, False, True],
)

st.caption(
    f"Showing {len(filtered)} of {len(data)} purchase orders."
)

st.caption(
    "High: highest modelled demand exposure first. "
    "Medium: longest delay first. "
    "Low: latest completed deliveries first."
)

if filtered.empty:
    st.warning("No purchase orders match the selected filters.")
    st.stop()


display_data = filtered[
    [
        "purchase_order_id",
        "supplier_name",
        "item_label",
        "severity",
        "delay_days",
        "stockout_days",
        "daily_demand",
        "priority_score",
    ]
].rename(
    columns={
        "purchase_order_id": "PO ID",
        "supplier_name": "Supplier",
        "item_label": "Item",
        "severity": "Severity",
        "delay_days": "Delay (Days)",
        "stockout_days": "Modelled Stockout Days",
        "daily_demand": "Daily Demand",
        "priority_score": "Priority Score",
    }
)


def colour_severity(value):
    colours = {
        "High": "#DC3545",
        "Medium": "#D97706",
        "Low": "#28A745",
    }

    return (
        f"color: {colours.get(value, '#808080')};"
        "font-weight: bold;"
    )


st.dataframe(
    display_data.style.map(
        colour_severity,
        subset=["Severity"],
    ),
    hide_index=True,
    use_container_width=True,
)


# 3. Individual purchase order investigation

st.header("3. Purchase Order Investigation")

order_options = {
    int(row["purchase_order_id"]): (
        f"PO {row['purchase_order_id']} | "
        f"{row['supplier_name']} | "
        f"{row['item_label']}"
    )
    for _, row in filtered.iterrows()
}

selected_po = st.selectbox(
    "Select Purchase Order",
    options=list(order_options.keys()),
    format_func=lambda po: order_options[po],
    index=None,
    placeholder="Choose a purchase order to investigate",
    key=f"po_selection_{severity_filter}_{supplier_filter}_{po_search}",
)

if selected_po is None:
    st.info(
        "Select a purchase order to view its details, "
        "supplier performance and generate an AI report."
    )
    st.stop()


order = data[
    data["purchase_order_id"] == selected_po
].iloc[0]

severity_icons = {
    "High": "🔴",
    "Medium": "🟠",
    "Low": "🟢",
}

a, b, c, d = st.columns(4)

a.metric(
    "Exception Severity",
    f"{severity_icons[order['severity']]} "
    f"{order['severity']}",
)

b.metric("Delivery Delay", f"{order['delay_days']} days")

c.metric(
    "Modelled Stockout Exposure",
    f"{order['stockout_days']} days",
)

d.metric("Priority Score", int(order["priority_score"]))

st.caption(
    f"Priority score = {order['stockout_days']} "
    f"stockout days × {order['daily_demand']} daily demand. "
    "This represents modelled demand exposure, not lost sales."
)

st.write(f"**Supplier:** {order['supplier_name']}")
st.write(f"**Item:** {order['item_label']}")
st.write(
    f"**Expected Delivery:** {order['expected_delivery_date']}"
)
st.write(
    f"**Actual Delivery:** {order['actual_delivery_date']}"
)

if order["severity"] == "High":
    st.error(
        "Priority investigation: review modelled stockout "
        "exposure and supplier performance."
    )

elif order["severity"] == "Medium":
    st.warning(
        "Delivery follow-up: investigate delays "
        "and monitor supplier reliability."
    )

else:
    st.success(
        "Routine monitoring: no delivery delay "
        "identified for this purchase order."
    )


# 4. Historical supplier performance

st.header("4. Historical Supplier Performance")

history = get_supplier_history(
    data,
    order["supplier_id"],
    order["actual_delivery_date"],
)

recent_history = get_supplier_history_90_days(
    data,
    order["supplier_id"],
    order["actual_delivery_date"],
)


def display_history(title, metrics):
    st.subheader(title)

    if metrics["total_orders"] == 0:
        st.warning("Insufficient historical supplier data.")
        return

    h1, h2 = st.columns(2)

    h1.metric("Total Orders", metrics["total_orders"])

    h2.metric(
        "Late Delivery Rate",
        f"{metrics['late_delivery_rate']:.2f}%",
    )

    st.write(
        f"**Delayed Orders:** {metrics['delayed_orders']}"
    )

    st.write(
        f"**Average Delay:** "
        f"{metrics['average_delay_days']} days"
    )

    st.write(
        f"**Modelled Stockout Days:** "
        f"{metrics['total_stockout_days']}"
    )


left, right = st.columns(2)

with left:
    display_history("Long-Term Supplier History", history)

with right:
    display_history("Preceding 90 Days", recent_history)

st.caption(
    "Supplier history includes only orders completed before "
    "the selected order's actual delivery date. "
    "Delivery reliability is not equivalent to OTIF."
)


# Visual supplier performance summary

st.subheader("Visual Supplier Performance Summary")

st.caption(f"Supplier: {order['supplier_name']}")


def delivery_chart(metrics, title):

    if metrics["total_orders"] == 0:
        st.info("Insufficient historical data.")
        return

    delayed = metrics["delayed_orders"]
    on_time = metrics["total_orders"] - delayed

    fig = go.Figure(
        data=[
            go.Pie(
                labels=["Delayed", "On Time"],
                values=[delayed, on_time],
                hole=0.65,
                marker=dict(
                    colors=["#DC3545", "#28A745"]
                ),
                textinfo="percent",
                sort=False,
            )
        ]
    )

    fig.add_annotation(
        text=f"{metrics['late_delivery_rate']:.1f}%<br>Delayed",
        x=0.5,
        y=0.5,
        showarrow=False,
        font=dict(size=20),
    )

    fig.update_layout(
        title=title,
        height=320,
        margin=dict(l=20, r=20, t=60, b=20),
        legend=dict(
            orientation="h",
            x=0.5,
            xanchor="center",
            y=-0.1,
        ),
    )

    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        f"{delayed} of {metrics['total_orders']} "
        "orders delivered late."
    )


chart_left, chart_right = st.columns(2)

with chart_left:
    delivery_chart(
        history,
        "Historical Delivery Performance"
    )

with chart_right:
    delivery_chart(
        recent_history,
        "Preceding 90 Days"
    )


# Average delay comparison

if (
    history["total_orders"] > 0
    and recent_history["total_orders"] > 0
):

    delay_chart = go.Figure(
        data=[
            go.Bar(
                x=[
                    "Historical Performance",
                    "Preceding 90 Days",
                ],
                y=[
                    history["average_delay_days"],
                    recent_history["average_delay_days"],
                ],
                marker_color=["#64748B", "#DC3545"],
                text=[
                    history["average_delay_days"],
                    recent_history["average_delay_days"],
                ],
                textposition="outside",
            )
        ]
    )

    delay_chart.update_layout(
        title="Average Delivery Delay Comparison",
        yaxis_title="Average Delay (Days)",
        height=350,
        margin=dict(l=20, r=20, t=60, b=20),
        yaxis=dict(rangemode="tozero"),
    )

    st.plotly_chart(
        delay_chart,
        use_container_width=True,
    )

st.caption(
    "Charts use Python-calculated historical metrics. "
    "The preceding 90-day period is a subset of the "
    "longer historical period."
)


# 5. Alternative supplier assessment

st.header("5. Alternative Supplier Assessment")

st.caption(
    "Potential sourcing alternatives based on historical "
    "deliveries of the same item before the expected delivery date."
)

alternatives = get_alternative_suppliers(data, order)

if alternatives:
    alternative_table = pd.DataFrame(alternatives)

    alternative_table = alternative_table.drop(
        columns=["supplier_id"]
    ).rename(columns={
        "supplier_name": "Supplier",
        "historical_orders": "Historical Orders",
        "late_delivery_rate": "Late Delivery (%)",
        "average_delay_days": "Average Delay (Days)",
        "average_quoted_lead_days": "Quoted Lead Time (Days)",
        "modelled_stockout_days": "Modelled Stockout Days",
        "evidence_strength": "Evidence Strength",
    })

    st.metric(
        "Potential Alternative Suppliers",
        len(alternatives),
    )

    st.dataframe(
        alternative_table,
        hide_index=True,
        use_container_width=True,
    )

    st.info(
        "Highest-ranked historical candidate: "
        + alternatives[0]["supplier_name"]
        + ". Verify availability, capacity, pricing, quality "
        "and supplier qualification before making a decision."
    )

    if all(
        supplier["evidence_strength"] == "Limited"
        for supplier in alternatives
    ):
        st.warning(
            "All candidates have limited historical evidence. "
            "Further supplier assessment is required."
        )

else:
    st.warning(
        "No historical alternative suppliers were found "
        "for this item. Consider external supplier sourcing."
    )


# 6. AI management report

st.header("6. AI Management Report")

if "reports" not in st.session_state:
    st.session_state.reports = {}

if st.button(
    "Generate AI Management Report",
    type="primary",
):
    with st.spinner("Analysing procurement evidence..."):
        try:
            result = workflow.invoke(
                {"po_id": selected_po}
            )

            if result.get("error"):
                st.error(result["error"])

            elif result.get("report"):
                st.session_state.reports[selected_po] = (
                    result["report"]
                )

            else:
                st.error("No management report was returned.")

        except Exception:
            st.error(
                "Report generation failed. "
                "Check the API connection and try again."
            )


if selected_po in st.session_state.reports:

    report = st.session_state.reports[selected_po]

    st.warning(
        "AI-generated analysis: verify factual claims "
        "against the calculated metrics above."
    )

    st.markdown(report)

   
    pdf_data = create_pdf_report(
        order,
        history,
        recent_history,
        alternatives,
        report,
    )

    download_left, download_right = st.columns(2)

    with download_left:
        st.download_button(
            label="Download PDF Report",
            data=pdf_data,
            file_name=f"procurement_report_PO{selected_po}.pdf",
            mime="application/pdf",
        )

    with download_right:
        st.download_button(
            label="Download Markdown Report",
            data=report,
            file_name=f"procurement_report_PO{selected_po}.md",
            mime="text/markdown",
        )



st.divider()

st.caption(
    "Human-in-the-loop decision support | "
    "No automatic purchasing decisions | "
    "No automatic supplier communication"
)
