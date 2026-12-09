# E-Commerce Sales Analysis (Olist)

## Objective
Analyze the Brazilian E-Commerce Public Dataset by Olist to understand sales trends, top product categories and top regions.

## Tools Used
Python (Pandas, Matplotlib), SQL (SQLite), Excel (Openpyxl), Data Visualization

## Dataset
Olist Brazilian E-Commerce Public Dataset (Kaggle): about 99K orders from 2016 to 2018.
Link: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

## Project Structure
- dataset/ : raw CSV files (not uploaded, download from Kaggle)
- sales_analysis.py : sales analysis and charts
- create_db.py : loads the CSV files into a SQLite database
- sql_queries/ : SQL queries
- excel_export.py, excel_report.py : cleaned data and Excel report
- excel_analysis/ : Excel file with summary sheets and charts
- dashboard.py, dashboard/ : sales dashboard image
- insights.py : calculates the key insights
- reports/ : charts

## Key Numbers (delivered orders)
- Total sales: 13.22M BRL
- Total orders: 96,478
- Average order value: 137.04 BRL

## Key Insights
1. Sales in 2018 were about 21% higher than 2017 (2018 data is partial).
2. November 2017 was the best month (987,765 BRL), likely due to Black Friday.
3. The top 3 categories (health_beauty, watches_gifts, bed_bath_table) bring about 26% of sales.
4. Sales are concentrated in a few states: SP alone is 38.3%, and SP, RJ and MG together are 63.4%.
5. Customers are mostly satisfied, with a high average review score.

## Recommendations
- Plan campaigns and stock before November.
- Focus marketing on the top categories and top states.
- Test growth in smaller states to reduce dependency on SP, RJ and MG.

## Dashboard
![Dashboard](dashboard/dashboard.png)
