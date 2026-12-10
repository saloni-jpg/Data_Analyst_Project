import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score, confusion_matrix

# loading the files
orders = pd.read_csv("dataset/olist_orders_dataset.csv")
items = pd.read_csv("dataset/olist_order_items_dataset.csv")
products = pd.read_csv("dataset/olist_products_dataset.csv")
customers = pd.read_csv("dataset/olist_customers_dataset.csv")
sellers = pd.read_csv("dataset/olist_sellers_dataset.csv")

# only delivered orders that have a delivery date
orders = orders[orders["order_status"] == "delivered"].copy()
orders = orders.dropna(subset=["order_delivered_customer_date"])

for col in ["order_purchase_timestamp", "order_delivered_customer_date", "order_estimated_delivery_date"]:
    orders[col] = pd.to_datetime(orders[col])

# target: 1 = delivered after the estimated date (late), 0 = on time
orders["is_late"] = (orders["order_delivered_customer_date"] > orders["order_estimated_delivery_date"]).astype(int)

# features known at the time of purchase
orders["est_days"] = (orders["order_estimated_delivery_date"] - orders["order_purchase_timestamp"]).dt.days
orders["purchase_month"] = orders["order_purchase_timestamp"].dt.month
orders["purchase_weekday"] = orders["order_purchase_timestamp"].dt.weekday
orders["purchase_hour"] = orders["order_purchase_timestamp"].dt.hour

# product size and weight
cols = ["product_id", "product_weight_g", "product_length_cm", "product_height_cm", "product_width_cm"]
items = items.merge(products[cols], on="product_id", how="left")
items["volume_cm3"] = items["product_length_cm"] * items["product_height_cm"] * items["product_width_cm"]

# one row per order
order_items = items.groupby("order_id").agg(
    total_price=("price", "sum"),
    total_freight=("freight_value", "sum"),
    n_items=("order_item_id", "count"),
    total_weight=("product_weight_g", "sum"),
    total_volume=("volume_cm3", "sum"),
    seller_id=("seller_id", "first"),
).reset_index()

# joining everything
data = orders.merge(order_items, on="order_id")
data = data.merge(customers[["customer_id", "customer_state"]], on="customer_id")
data = data.merge(sellers[["seller_id", "seller_state"]], on="seller_id")
data["same_state"] = (data["customer_state"] == data["seller_state"]).astype(int)

# filling missing sizes and weights with the median
for c in ["total_weight", "total_volume"]:
    data[c] = data[c].fillna(data[c].median())

features = ["est_days", "purchase_month", "purchase_weekday", "purchase_hour",
            "total_price", "total_freight", "n_items", "total_weight",
            "total_volume", "same_state"]
X = pd.concat([data[features], pd.get_dummies(data["customer_state"], prefix="state")], axis=1)
y = data["is_late"]

print("Orders used:", len(data))
print("Late orders %:", round(y.mean() * 100, 1))
print("Accuracy if we always guess 'on time':", round((1 - y.mean()) * 100, 1), "%")

# splitting into train and test
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# training the model (late orders are rare, so we balance the classes)
model = RandomForestClassifier(
    n_estimators=150, max_depth=12, min_samples_leaf=20,
    class_weight="balanced", random_state=42, n_jobs=-1
)
model.fit(X_train, y_train)

# testing the model
pred = model.predict(X_test)
proba = model.predict_proba(X_test)[:, 1]

print("\nClassification report:")
print(classification_report(y_test, pred, target_names=["On time", "Late"]))
print("ROC-AUC:", round(roc_auc_score(y_test, proba), 3))
print("\nConfusion matrix (rows = real, columns = predicted):")
print(confusion_matrix(y_test, pred))

# which features matter most
imp = pd.Series(model.feature_importances_, index=X.columns).sort_values(ascending=False).head(10)
print("\nTop 10 important features:")
print(imp.round(3))

plt.figure(figsize=(8, 5))
plt.barh(imp.index, imp.values, color="tab:blue")
plt.gca().invert_yaxis()
plt.title("Top 10 Features for Predicting Late Delivery")
plt.xlabel("Importance")
plt.tight_layout()
plt.savefig("reports/late_delivery_features.png")
print("\nChart saved")
