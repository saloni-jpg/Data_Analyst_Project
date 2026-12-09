import pandas as pd
from openpyxl.chart import LineChart, BarChart, Reference

data = pd.read_csv("excel_analysis/sales_clean.csv")

# sales per month
monthly = data.groupby("month")["price"].sum().reset_index()
monthly.columns = ["Month", "Sales"]

# top 10 categories
categories = data.groupby("category")["price"].sum()
categories = categories.sort_values(ascending=False).head(10).reset_index()
categories.columns = ["Category", "Sales"]

# top 10 states
states = data.groupby("customer_state")["price"].sum()
states = states.sort_values(ascending=False).head(10).reset_index()
states.columns = ["State", "Sales"]

with pd.ExcelWriter("excel_analysis/sales_analysis.xlsx", engine="openpyxl") as writer:
    monthly.to_excel(writer, sheet_name="Monthly Sales", index=False)
    categories.to_excel(writer, sheet_name="Top Categories", index=False)
    states.to_excel(writer, sheet_name="Top States", index=False)

    # chart 1: monthly sales
    ws = writer.sheets["Monthly Sales"]
    chart = LineChart()
    chart.title = "Monthly Sales (BRL)"
    chart.add_data(Reference(ws, min_col=2, min_row=1, max_row=len(monthly) + 1), titles_from_data=True)
    chart.set_categories(Reference(ws, min_col=1, min_row=2, max_row=len(monthly) + 1))
    chart.width = 24
    chart.height = 12
    ws.add_chart(chart, "D2")

    # chart 2: top categories
    ws = writer.sheets["Top Categories"]
    chart = BarChart()
    chart.title = "Top 10 Categories by Sales"
    chart.add_data(Reference(ws, min_col=2, min_row=1, max_row=len(categories) + 1), titles_from_data=True)
    chart.set_categories(Reference(ws, min_col=1, min_row=2, max_row=len(categories) + 1))
    chart.width = 24
    chart.height = 12
    ws.add_chart(chart, "D2")

    # chart 3: top states
    ws = writer.sheets["Top States"]
    chart = BarChart()
    chart.title = "Top 10 States by Sales"
    chart.add_data(Reference(ws, min_col=2, min_row=1, max_row=len(states) + 1), titles_from_data=True)
    chart.set_categories(Reference(ws, min_col=1, min_row=2, max_row=len(states) + 1))
    chart.width = 24
    chart.height = 12
    ws.add_chart(chart, "D2")

print("Excel report created")