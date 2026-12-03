
from io import BytesIO
from turtle import heading
from xml.sax.saxutils import escape

from matplotlib.figure import Figure

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image,
    PageBreak
)

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet

from report_sources import get_data_sources


def create_proactive_pdf(
    order,
    history,
    recent_history,
    alternatives,
    report
):

    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )

    styles = getSampleStyleSheet()
    story = []

    def paragraph(text, style="Normal"):
        return Paragraph(
            escape(str(text)),
            styles[style]
        )

    def heading(text):
        story.append(Spacer(1, 12))
        story.append(paragraph(text, "Heading2"))
        story.append(Spacer(1, 6))

    def add_table(rows, widths):

        formatted = [
            [paragraph(value) for value in row]
            for row in rows
        ]

        table = Table(
            formatted,
            colWidths=widths,
            repeatRows=1
        )

        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0),
             colors.HexColor("#DCE6F1")),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1),
             [colors.white, colors.HexColor("#F4F6F8")]),
            ("GRID", (0, 0), (-1, -1),
             0.4, colors.lightgrey),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ("TOPPADDING", (0, 0), (-1, -1), 7)
        ]))

        story.append(table)
        story.append(Spacer(1, 10))

    def add_markdown(text):

        for line in text.splitlines():

            line = line.strip()

            if not line:
                continue

            if line.startswith("#"):
                heading(line.lstrip("#").strip())
            else:
                story.append(
                    paragraph(line.replace("**", ""))
                )
                story.append(Spacer(1, 5))

    # Report title

    story.append(paragraph(
        "Proactive Procurement Risk and Mitigation Report",
        "Title"
    ))

    story.append(paragraph(
        f"Purchase Order {order['purchase_order_id']}",
        "Heading2"
    ))

    story.append(paragraph(
        "SIMULATED SCENARIO | HUMAN APPROVAL REQUIRED"
    ))

    # 1. Open-order risk summary

    heading("1. Open Purchase Order Assessment")

    rows = [
        ["Risk Indicator", "Value"],
        ["Supplier", order["supplier_name"]],
        ["Product", order["item_label"]],
        ["Simulation Date", order["simulation_date"]],
        ["Risk Severity", order["severity"]],
        ["Expected Delivery", order["expected_delivery_date"]],
        ["Anticipated Delivery", order["anticipated_delivery_date"]],
        ["Anticipated Delay",
         f"{order['anticipated_delay_days']} days"],
        ["Inventory Coverage",
         f"{order['inventory_coverage_days']} days"],
        ["Potential Stockout",
         f"{order['potential_stockout_days']} days"],
        ["Daily Demand", order["daily_demand"]],
        ["Priority Score", order["priority_score"]]
    ]

    add_table(rows, [190, 325])

    story.append(paragraph(
        "Anticipated delays are simulated inputs, not AI "
        "predictions. Potential stockouts are calculated "
        "exposures, not actual inventory shortages."
    ))

    # 2. Supplier performance

    story.append(PageBreak())

    heading("2. Historical Supplier Performance")


    if history["total_orders"] > 0:

        fig = Figure(figsize=(7, 3.2))
        ax = fig.subplots()

        delayed = history["delayed_orders"]
        on_time = history["total_orders"] - delayed

        ax.pie(
            [delayed, on_time],
            labels=["Delayed", "On Time"],
            colors=["#DC3545", "#28A745"],
            autopct="%1.1f%%",
            startangle=90,
            wedgeprops={"width": 0.42}
        )

        ax.set_title("Historical Delivery Performance")

        chart = BytesIO()
        fig.savefig(
            chart,
            format="png",
            dpi=160,
            bbox_inches="tight"
        )
        chart.seek(0)
        chart_image = Image(chart)

        scale = min(
            300 / chart_image.imageWidth,
            190 / chart_image.imageHeight
        )

        chart_image.drawWidth = chart_image.imageWidth * scale
        chart_image.drawHeight = chart_image.imageHeight * scale
        chart_image.hAlign = "CENTER"

        story.append(chart_image)

        add_table([
            ["Performance Indicator", "Value"],
            ["Historical Orders", history["total_orders"]],
            ["Delayed Orders", delayed],
            ["Late Delivery Rate",
             f"{history['late_delivery_rate']:.2f}%"],
            ["Average Delay",
             f"{history['average_delay_days']} days"]
        ], [250, 265])

    else:
        story.append(paragraph(
            "Insufficient historical supplier evidence."
        ))

    if recent_history["total_orders"] == 0:

        story.append(paragraph(
            "No supplier deliveries were recorded within "
            "the 90 days preceding the simulation date."
        ))

    else:

        add_table([
            ["Preceding 90 Days", "Value"],
            ["Orders", recent_history["total_orders"]],
            ["Late Delivery Rate",
             f"{recent_history['late_delivery_rate']:.2f}%"],
            ["Average Delay",
             f"{recent_history['average_delay_days']} days"]
        ], [250, 265])

    # 3. Alternative suppliers

    heading("3. Alternative Supplier Assessment")

    if not alternatives.empty:

        rows = [[
            "Supplier",
            "Orders",
            "Late Rate",
            "Indicative Lead",
            "Within Coverage",
            "Evidence"
        ]]

        for _, supplier in alternatives.iterrows():

            rows.append([
                supplier["supplier_name"],
                supplier["historical_orders"],
                f"{supplier['late_delivery_rate']:.1f}%",
                f"{supplier['indicative_lead_days']:.1f} days",
                supplier["within_inventory_coverage"],
                supplier["evidence_strength"]
            ])

        add_table(
            rows,
            [155, 45, 65, 80, 85, 85]
        )

        story.append(paragraph(
            "Indicative lead time equals historical average "
            "quoted lead time plus average delay. Supplier "
            "availability, capacity and delivery commitments "
            "must be independently confirmed."
        ))

    else:

        story.append(paragraph(
            "No historical alternative sourcing candidates "
            "were identified."
        ))

    # 4. AI-generated recommendations

    story.append(PageBreak())

    heading("4. AI-Generated Management Analysis")

    add_markdown(report)

    # 5. Data provenance

    add_markdown(get_data_sources(order))

    # Page footer

    def footer(canvas, doc):

        canvas.setFont("Helvetica", 8)

        canvas.drawString(
            36, 20,
            "Proactive Procurement Risk Assistant | Synthetic Data"
        )

        canvas.drawRightString(
            A4[0] - 36,
            20,
            f"Page {doc.page}"
        )

    doc.build(
        story,
        onFirstPage=footer,
        onLaterPages=footer
    )

    buffer.seek(0)

    return buffer.getvalue()
