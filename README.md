# E-Commerce Sales Analysis (Olist)

## Objective
Analyze the Brazilian E-Commerce Public Dataset by Olist to understand sales trends, top product categories, top regions and the effect of delivery time on customer reviews.

## Tools Used
Python (Pandas, Matplotlib), SQL (SQLite), Excel (Openpyxl), Data Visualization, PDF reporting

## Dataset
Olist Brazilian E-Commerce Public Dataset (Kaggle): about 99K orders from 2016 to 2018.
Link: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

## Project Structure
- dataset/ : raw CSV files (not uploaded, download from Kaggle)
- python_analysis/ : data cleaning and delivery vs review analysis
- sales_analysis.py : sales analysis and charts
- create_db.py : loads the CSV files into a SQLite database
- sql_queries/ : SQL queries
- excel_export.py, excel_report.py : cleaned data and Excel report
- excel_analysis/ : Excel file with summary sheets and charts
- dashboard.py, dashboard/ : sales dashboard image
- insights.py : calculates the key insights
- create_report.py, reports/ : charts and PDF report

## Key Numbers (delivered orders)
- Total sales: 13.22M BRL
- Total orders: 96,478
- Average order value: 137.04 BRL
- Average review score: 4.16 out of 5
- Average delivery time: 12.1 days (median 10 days)

## Key Insights
1. Sales in 2018 were about 21% higher than 2017 (2018 data is partial).
2. November 2017 was the best month (987,765 BRL), likely due to Black Friday.
3. The top 3 categories (health_beauty, watches_gifts, bed_bath_table) bring about 26% of sales.
4. Sales are concentrated in a few states: SP alone is 38.3%, and SP, RJ and MG together are 63.4%.
5. About 8.1% of orders were delivered late. On-time orders have an average review score of 4.29, while late orders have only 2.57.

## Recommendations
- Plan campaigns and stock before November.
- Focus marketing on the top categories and top states.
- Test growth in smaller states to reduce dependency on SP, RJ and MG.
- Reduce late deliveries, since they strongly reduce customer satisfaction.

## Limitations
- 2016 and part of 2018 have incomplete data.
- The analysis shows relationships, not proof of cause.

## Dashboard
![Dashboard](dashboard/dashboard.png)

## Delivery vs Review
![Delivery vs Review](reports/delivery_vs_review.png)

## Full Report
[Click here to open the full report](reports/sales_report.pdf)

## Part 2: Late Delivery Prediction (Machine Learning)
Built a Random Forest classifier (scikit-learn) to predict whether an order will be delivered after its estimated date, using only information available when the order is placed (estimated delivery days, purchase month, freight, price, weight, volume, state).

- Data: 96,470 delivered orders, 8.1% late
- Result on the test set: ROC-AUC 0.77, 58% of late orders detected (recall), 22% precision
- Most important features: purchase month, estimated delivery days, freight value
- Code: python_analysis/late_delivery_model.py

Limitations: the train/test split is random and not time-based, and precision is low, so the model works best as a screening tool.

![Feature importance](reports/late_delivery_features.png)
