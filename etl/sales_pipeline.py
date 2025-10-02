import pandas as pd
import sqlite3
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
DB_PATH = Path(__file__).resolve().parents[1] / "db" / "sales.db"

RAW_CUSTOMERS = DATA_DIR / "raw_customers.csv"
RAW_ORDERS = DATA_DIR / "raw_orders.csv"
TRANSFORMED = DATA_DIR / "transformed_sales.csv"

def run_pipeline():
    customers = pd.read_csv(RAW_CUSTOMERS)
    orders = pd.read_csv(RAW_ORDERS)
    sales = orders.merge(customers, on="customer_id", how="left")
    sales["total_amount"] = sales["quantity"] * sales["price_eur"]
    sales.to_csv(TRANSFORMED, index=False)

    conn = sqlite3.connect(DB_PATH)
    sales.to_sql("sales", conn, if_exists="replace", index=False)
    conn.close()
    print("✅ Pipeline executed successfully! Rows:", len(sales))

if __name__ == "__main__":
    run_pipeline()
