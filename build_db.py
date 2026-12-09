"""Step 1: load the raw Online Retail II data (1,067,371 lines) into SQLite as table `transactions`.
Needs: pip install rdata pandas"""
import sqlite3
from pathlib import Path
import pandas as pd
import rdata

HERE = Path(__file__).parent
conv = rdata.conversion.convert(rdata.parser.parse_file(HERE / "data" / "onlineretail2.rda"))
df = conv["onlineretail2"].reset_index(drop=True)
df["InvoiceDate"] = (pd.to_datetime(df["InvoiceDate"], unit="s", utc=True)
                     .dt.tz_convert("Europe/London").dt.strftime("%Y-%m-%d %H:%M:%S"))
df["CustomerID"] = df["CustomerID"].astype("Int64")
df["Quantity"] = df["Quantity"].astype(int)
df = df.rename(columns={"Invoice": "invoice", "StockCode": "stock_code", "Description": "description",
                        "Quantity": "quantity", "InvoiceDate": "invoice_date", "Price": "unit_price",
                        "CustomerID": "customer_id", "Country": "country"})
con = sqlite3.connect(HERE / "retail.db")
df.to_sql("transactions", con, if_exists="replace", index=False, chunksize=50000)
for col in ("invoice_date", "stock_code", "customer_id"):
    con.execute(f"CREATE INDEX IF NOT EXISTS ix_{col} ON transactions({col})")
con.commit()
print(f"Loaded {len(df):,} rows into retail.db")
