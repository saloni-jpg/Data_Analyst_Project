import pandas as pd
import matplotlib.pyplot as plt

# loading all the files
orders = pd.read_csv("dataset/olist_orders_dataset.csv")
items = pd.read_csv("dataset/olist_order_items_dataset.csv")
products = pd.read_csv("dataset/olist_products_dataset.csv")
names = pd.read_csv("dataset/product_category_name_translation.csv")

print("Files loaded")
print("Orders shape:", orders.shape)
print("Missing values in orders:")
print(orders.isnull().sum())

# joining the tables
data = orders.merge(items, on="order_id")
data = data.merge(products, on="product_id")
data = data.merge(names, on="product_category_name", how="left")

# only delivered orders count as sales
data = data[data["order_status"] == "delivered"]

# making a month column from the purchase date
data["order_purchase_timestamp"] = pd.to_datetime(data["order_purchase_timestamp"])
data["month"] = data["order_purchase_timestamp"].dt.strftime("%Y-%m")

# basic numbers
total_sales = data["price"].sum()
total_orders = data["order_id"].nunique()
avg_order = total_sales / total_orders

print("\nTotal Sales:", round(total_sales, 2))
print("Total Orders:", total_orders)
print("Average Order Value:", round(avg_order, 2))

# sales per month
monthly_sales = data.groupby("month")["price"].sum()

plt.figure(figsize=(12, 5))
plt.plot(monthly_sales.index, monthly_sales.values)
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales (BRL)")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("reports/monthly_sales.png")
plt.show()

# top 10 categories
top_categories = data.groupby("product_category_name_english")["price"].sum()
top_categories = top_categories.sort_values(ascending=False).head(10)

print("\nTop 10 Categories:")
print(top_categories)

plt.figure(figsize=(10, 5))
plt.barh(top_categories.index, top_categories.values)
plt.title("Top 10 Categories by Sales")
plt.xlabel("Sales (BRL)")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig("reports/top_categories.png")
plt.show()