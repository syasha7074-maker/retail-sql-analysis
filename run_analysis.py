"""Run every SQL file in sql/ against retail.db and save each result set to results/*.csv."""
import re, sqlite3, time
from pathlib import Path
import pandas as pd

HERE = Path(__file__).parent
con = sqlite3.connect(HERE / "retail.db")
for f in sorted((HERE / "sql").glob("*.sql")):
    text = re.sub(r"--[^\n]*", "", f.read_text())
    stmts = [s.strip() for s in text.split(";") if s.strip()]
    t = time.time(); n = 0
    for s in stmts:
        if s.upper().startswith(("SELECT", "WITH")):
            n += 1
            df = pd.read_sql_query(s, con)
            df.to_csv(HERE / "results" / f"{f.stem}{'_' + str(n) if n > 1 or f.stem.startswith('01') else ''}.csv", index=False)
        else:
            con.executescript(s + ";")
    print(f"{f.name}: {time.time() - t:.1f}s")
