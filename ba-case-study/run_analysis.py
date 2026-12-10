"""Run sql/returns_analysis.sql against retail.db and save each result to results/.

Usage: python run_analysis.py path/to/retail.db
Build retail.db first with ../build_db.py (repo root).
"""
import sqlite3, sys, pathlib
import pandas as pd

db = sys.argv[1] if len(sys.argv) > 1 else "retail.db"
con = sqlite3.connect(db)
sql = pathlib.Path(__file__).with_name("sql").joinpath("returns_analysis.sql").read_text()
names = ["q1_headline_vs_everyday", "q2_size_bands", "q3_monthly_rates", "q4_top_returned_products", "q5_data_gaps"]
statements = [s.strip() for s in sql.split(";") if "SELECT" in s.upper()]
out = pathlib.Path(__file__).with_name("results"); out.mkdir(exist_ok=True)
for name, stmt in zip(names, statements):
    df = pd.read_sql(stmt, con)
    df.to_csv(out / f"{name}.csv", index=False)
    print(f"\n== {name} ==\n{df.to_string(index=False)}")
