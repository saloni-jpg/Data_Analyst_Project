import pandas as pd
import matplotlib.pyplot as plt

orders = pd.read_csv("dataset/olist_orders_dataset.csv")
reviews = pd.read_csv("dataset/olist_order_reviews_dataset.csv")

# changing dates
orders["order_purchase_timestamp"] = pd.to_datetime(orders["order_purchase_timestamp"])
orders["order_delivered_customer_date"] = pd.to_datetime(orders["order_delivered_customer_date"])
orders["order_estimated_delivery_date"] = pd.to_datetime(orders["order_estimated_delivery_date"])

# only delivered orders with a delivery date
d = orders[orders["order_status"] == "delivered"].copy()
d = d.dropna(subset=["order_delivered_customer_date"])

# delivery days and late flag
d["delivery_days"] = (d["order_delivered_customer_date"] - d["order_purchase_timestamp"]).dt.days
d["is_late"] = d["order_delivered_customer_date"] > d["order_estimated_delivery_date"]

# some orders have more than one review, so taking the average per order
review_score = reviews.groupby("order_id")["review_score"].mean().reset_index()
d = d.merge(review_score, on="order_id", how="left")

# results
print("Average review score:", round(d["review_score"].mean(), 2))
print("Average delivery days:", round(d["delivery_days"].mean(), 1))
print("Late orders %:", round(d["is_late"].mean() * 100, 1))

print("\nAverage review score (late vs on time):")
print(d.groupby("is_late")["review_score"].mean().round(2))

# chart
scores = d.groupby("is_late")["review_score"].mean()
plt.figure(figsize=(6, 5))
plt.bar(["On time", "Late"], scores.values, color=["tab:green", "tab:red"])
plt.title("Average Review Score: On Time vs Late")
plt.ylabel("Review score (out of 5)")
plt.ylim(0, 5)
plt.tight_layout()
plt.savefig("reports/delivery_vs_review.png")
print("\nChart saved")
