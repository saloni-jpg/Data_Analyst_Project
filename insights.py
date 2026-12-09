import pandas as pd

data = pd.read_csv("excel_analysis/sales_clean.csv")

total = data["price"].sum()

monthly = data.groupby("month")["price"].sum()
cat = data.groupby("category")["price"].sum().sort_values(ascending=False)
state = data.groupby("customer_state")["price"].sum().sort_values(ascending=False)
year = data.groupby("year")["price"].sum()

print("Total sales:", round(total, 2))
print("\nBest month:", monthly.idxmax(), "->", round(monthly.max(), 2))
print("Weakest month:", monthly.idxmin(), "->", round(monthly.min(), 2))

print("\nSales by year:")
print(year.round(2))

print("\nTop 3 categories:")
print(cat.head(3).round(2))
print("Top 3 categories share: ", round(cat.head(3).sum() / total * 100, 1), "%")

print("\nTop 3 states:")
print(state.head(3).round(2))
print("Top 3 states share: ", round(state.head(3).sum() / total * 100, 1), "%")
print("SP share:", round(state["SP"] / total * 100, 1), "%")
