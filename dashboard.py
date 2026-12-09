import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("excel_analysis/sales_clean.csv")

total_sales = data["price"].sum()
total_orders = data["order_id"].nunique()
avg_order = total_sales / total_orders

monthly = data.groupby("month")["price"].sum()

top_cat = data.groupby("category")["price"].sum()
top_cat = top_cat.sort_values(ascending=False).head(10)

top_states = data.groupby("customer_state")["price"].sum()
top_states = top_states.sort_values(ascending=False).head(10)

fig = plt.figure(figsize=(16, 10))
fig.suptitle("E-Commerce Sales Dashboard (Olist)", fontsize=20, fontweight="bold")

fig.text(0.15, 0.89, f"Total Sales\n{total_sales/1e6:.2f}M BRL", ha="center", fontsize=14)
fig.text(0.50, 0.89, f"Total Orders\n{total_orders:,}", ha="center", fontsize=14)
fig.text(0.85, 0.89, f"Avg Order Value\n{avg_order:.2f} BRL", ha="center", fontsize=14)

ax1 = fig.add_axes([0.06, 0.50, 0.90, 0.30])
ax1.plot(monthly.index, monthly.values, color="tab:blue")
ax1.set_title("Monthly Sales")
ax1.tick_params(axis="x", rotation=90)

ax2 = fig.add_axes([0.20, 0.08, 0.30, 0.30])
ax2.barh(top_cat.index, top_cat.values, color="tab:green")
ax2.invert_yaxis()
ax2.set_title("Top 10 Categories")

ax3 = fig.add_axes([0.60, 0.08, 0.36, 0.30])
ax3.bar(top_states.index, top_states.values, color="tab:orange")
ax3.set_title("Top 10 States")

plt.savefig("dashboard/dashboard.png", dpi=150)
print("Dashboard saved")
