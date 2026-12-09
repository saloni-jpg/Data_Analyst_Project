from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image

styles = getSampleStyleSheet()
doc = SimpleDocTemplate("reports/sales_report.pdf", pagesize=A4,
                        leftMargin=2*cm, rightMargin=2*cm,
                        topMargin=2*cm, bottomMargin=2*cm)
story = []

def heading(text):
    story.append(Spacer(1, 12))
    story.append(Paragraph(text, styles["Heading2"]))

def points(items):
    for item in items:
        story.append(Paragraph("&bull; " + item, styles["BodyText"]))
        story.append(Spacer(1, 4))

story.append(Paragraph("E-Commerce Sales Analysis (Olist)", styles["Title"]))
story.append(Paragraph("Prepared by Saloni Arage", styles["Normal"]))

heading("1. Objective")
story.append(Paragraph(
    "To analyze the Olist Brazilian E-Commerce dataset and find sales trends, "
    "top product categories, top states and the effect of delivery time on "
    "customer reviews.", styles["BodyText"]))

heading("2. Dataset and Tools")
story.append(Paragraph(
    "Dataset: Olist Brazilian E-Commerce Public Dataset (Kaggle), about 99K orders "
    "from 2016 to 2018. Tools: Python (Pandas, Matplotlib), SQL (SQLite) and Excel.",
    styles["BodyText"]))

heading("3. Method")
points([
    "Loaded and joined orders, items, products, customers and reviews tables.",
    "Cleaned the data: removed duplicates, converted dates, kept only delivered orders.",
    "Wrote SQL queries for order status, total sales, top categories, top states and review score.",
    "Built an Excel report and a dashboard with monthly, category and state charts.",
])

heading("4. Key Numbers (delivered orders)")
points([
    "Total sales: 13.22M BRL",
    "Total orders: 96,478",
    "Average order value: 137.04 BRL",
    "Average review score: 4.16 out of 5",
    "Average delivery time: 12.1 days (median 10 days)",
])

heading("5. Dashboard")
story.append(Image("dashboard/dashboard.png", width=17*cm, height=10.6*cm))

heading("6. Key Insights")
points([
    "Sales in 2018 were about 21% higher than 2017 (2018 data is partial).",
    "November 2017 was the best month (987,765 BRL), likely due to Black Friday.",
    "The top 3 categories (health_beauty, watches_gifts, bed_bath_table) bring about 26% of sales.",
    "SP alone makes 38.3% of sales, and SP, RJ and MG together make 63.4%.",
    "About 8.1% of orders were delivered late. On-time orders have an average review "
    "score of 4.29, while late orders have only 2.57.",
])

story.append(Image("reports/delivery_vs_review.png", width=8*cm, height=6.7*cm))

heading("7. Recommendations")
points([
    "Plan stock and campaigns before November, the peak season.",
    "Focus marketing on the top categories and the top 3 states.",
    "Test growth in smaller states to reduce dependency on SP, RJ and MG.",
    "Reduce late deliveries, since they strongly reduce customer satisfaction.",
])

heading("8. Limitations")
points([
    "2016 and part of 2018 have incomplete data.",
    "The analysis shows relationships, not proof of cause.",
])

doc.build(story)
print("PDF created")
