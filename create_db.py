import sqlite3
import pandas as pd
import glob
import os

conn = sqlite3.connect("olist.db")

for file in glob.glob("dataset/*.csv"):
    table_name = os.path.basename(file).replace(".csv", "")
    df = pd.read_csv(file)
    df.to_sql(table_name, conn, if_exists="replace", index=False)
    print("Added table:", table_name)

conn.close()
print("Database ready")