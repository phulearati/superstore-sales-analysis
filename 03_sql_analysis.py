import os
os.environ["DISABLE_SQLALCHEMY_CEXT_RUNTIME"] = "1"

import pandas as pd
from sqlalchemy import text
from config import get_engine

os.makedirs("outputs/sql_results", exist_ok=True)
engine = get_engine()

with open("sql/analysis_queries.sql", encoding="utf-8") as f:
    blocks = [b.strip() for b in f.read().split(";") if b.strip()]

with engine.connect() as conn:
    for i, block in enumerate(blocks, 1):
        title = block.splitlines()[0].lstrip("- ").strip()
        result = pd.read_sql(text(block), conn)
        print(f"\n{title}\n{result.to_string(index=False)}")
        result.to_csv(f"outputs/sql_results/q{i}.csv", index=False)