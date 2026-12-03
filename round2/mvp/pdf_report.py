
import re
from io import BytesIO
from xml.sax.saxutils import escape

from matplotlib.figure import Figure

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    Table,
    TableStyle,
    PageBreak,
)


def create_pdf_report(
    order,
    history,
    recent_history,
    alternatives,
    report,
):
    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36,
    )

    styles = getSampleStyleSheet()
    story = []

    def add_text(text, style="BodyText"):
        story.append(
            Paragraph(escape(str(text)), styles[style])
        )
        story.append(Spacer(1, 8))

    def add_table(rows, widths):
        formatted = [
            [
                Paragraph(escape(str(value)), styles["BodyText"])
                for value in row
            ]
            for row in rows
        ]

        table = Table(
            formatted,
            colWidths=widths,
            repeatRows=1,
        )

        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0),
             colors.HexColor("#DCE6F1")),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1),
             [colors.white, colors.HexColor("#F3F4F6")]),
            ("GRID", (0, 0), (-1, -1),
             0.4, colors.lightgrey),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ]))

        story.append(table)
        story.append(Spacer(1, 12))

    def add_figure(fig, width, height):
        image_buffer = BytesIO()

        fig.savefig(
            image_buffer,
            format="png",
            dpi=160,
            bbox_inches="tight",
            facecolor="white",
        )

        image_buffer.seek(0)

        story.append(
            Image(image_buffer, width=width, height=height)
        )

        story.append(Spacer(1, 12))

    # Executive summary

    add_text("Procurement Management Report", "Title")

    add_text(
        "AI-assisted procurement risk and mitigation assessment"
    )

    add_text(
        "Synthetic historical data | Human approval required"
    )

    add_text("1. Purchase Order Overview", "Heading2")

    add_table([
        ["Metric", "Value"],
        ["Purchase Order", order["purchase_order_id"]],
        ["Supplier", order["supplier_name"]],
        ["Item", order["item_label"]],
        ["Severity", order["severity"]],
        ["Delivery Delay", f"{order['delay_days']} days"],
        ["Modelled Stockout Exposure",
         f"{order['stockout_days']} days"],
        ["Priority Score", order["priority_score"]],
        ["Expected Delivery", order["expected_delivery_date"]],
        ["Actual Delivery", order["actual_delivery_date"]],
    ], [180, 335])

    # Supplier performance charts

    add_text("2. Visual Supplier Performance", "Heading2")

    fig = Figure(figsize=(8, 3.2))
    axes = fig.subplots(1, 2)

    periods = [
        (history, "Historical Performance"),
        (recent_history, "Preceding 90 Days"),
    ]

    for ax, (metrics, title) in zip(axes, periods):

        ax.set_title(title, fontsize=11)

        if metrics["total_orders"] == 0:
            ax.text(
                0.5, 0.5,
                "Insufficient data",
                ha="center",
                va="center",
            )
            ax.axis("off")
            continue

        delayed = metrics["delayed_orders"]
        on_time = metrics["total_orders"] - delayed

        ax.pie(
            [delayed, on_time],
            colors=["#DC3545", "#28A745"],
            startangle=90,
            wedgeprops={"width": 0.35},
        )

        ax.text(
            0, 0,
            f"{metrics['late_delivery_rate']:.1f}%\nDelayed",
            ha="center",
            va="center",
            fontsize=12,
        )

        ax.set_xlabel(
            f"{delayed} of {metrics['total_orders']} orders late"
        )

    fig.legend(
        ["Delayed", "On time"],
        loc="lower center",
        ncol=2,
    )

    fig.tight_layout(rect=[0, 0.12, 1, 1])

    add_figure(fig, 480, 195)

    # Average delay comparison

    if (
        history["total_orders"] > 0
        and recent_history["total_orders"] > 0
    ):
        fig = Figure(figsize=(7, 3))
        ax = fig.subplots()

        values = [
            history["average_delay_days"],
            recent_history["average_delay_days"],
        ]

        bars = ax.bar(
            ["Historical", "Preceding 90 Days"],
            values,
            color=["#64748B", "#DC3545"],
        )

        ax.bar_label(bars, fmt="%.2f", padding=4)
        ax.set_ylabel("Average Delay (Days)")
        ax.set_title("Average Delivery Delay Comparison")
        ax.set_ylim(0, max(max(values) * 1.2, 1))
        fig.tight_layout()

        add_figure(fig, 470, 200)

    add_text(
        "The preceding 90-day period is a subset of the "
        "historical period. Delivery timeliness is not OTIF."
    )

    # Alternative supplier assessment

    story.append(PageBreak())

    add_text("3. Alternative Supplier Assessment", "Heading2")

    if alternatives:

        rows = [[
            "Supplier",
            "Orders",
            "Late %",
            "Avg. Delay",
            "Lead Days",
            "Evidence",
        ]]

        for supplier in alternatives:
            rows.append([
                supplier["supplier_name"],
                supplier["historical_orders"],
                f"{supplier['late_delivery_rate']:.1f}%",
                supplier["average_delay_days"],
                supplier["average_quoted_lead_days"],
                supplier["evidence_strength"],
            ])

        add_table(rows, [165, 50, 60, 75, 75, 90])

        add_text(
            "Historical sourcing candidates only. "
            "Availability, capacity, pricing, quality and "
            "qualification must be verified before switching."
        )

    else:
        add_text("No historical alternative suppliers identified.")

    # AI-generated management analysis

    story.append(PageBreak())

    add_text("4. AI Management Analysis", "Heading2")

    add_text(
        "Verify all AI-generated claims against the "
        "calculated procurement evidence."
    )

    for line in report.splitlines():

        line = line.strip()

        if not line:
            continue

        if line.startswith("#"):
            heading = line.lstrip("#").strip()
            heading = heading.replace("**", "")
            add_text(heading, "Heading3")

        elif line.startswith("---"):
            story.append(Spacer(1, 8))

        else:
            clean_line = re.sub(r"\*\*(.*?)\*\*", r"\1", line)
            add_text(clean_line)

    add_text("Human Review and Approval", "Heading2")

    add_text(
        "This report supports procurement decisions using "
        "synthetic historical data. No purchase orders, "
        "supplier changes or emails are executed automatically."
    )

    def footer(canvas, document):
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(colors.grey)
        canvas.drawString(
            36, 20, "Procurement Risk Assistant"
        )
        canvas.drawRightString(
            A4[0] - 36, 20, f"Page {document.page}"
        )

    doc.build(
        story,
        onFirstPage=footer,
        onLaterPages=footer,
    )

    buffer.seek(0)

    return buffer.getvalue()
