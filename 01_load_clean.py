import os
os.environ["DISABLE_SQLALCHEMY_CEXT_RUNTIME"] = "1"




import pandas as pd
from sqlalchemy import text
from config import get_engine

# 1. LOAD
try:
    df = pd.read_csv("data/train.csv", encoding="utf-8")
except UnicodeDecodeError:
    df = pd.read_csv("data/train.csv", encoding="cp1252")

print("Shape:", df.shape)
df.info()
print(df.head())

# 2. CLEAN COLUMN NAMES ("Order ID" -> "order_id")
df.columns = (df.columns.str.strip().str.lower()
              .str.replace(" ", "_").str.replace("-", "_"))

# 3. MISSING VALUES
print("\nMissing values:\n", df.isnull().sum())
df.loc[df["postal_code"].isnull(), "postal_code"] = 5401   # Burlington, Vermont
df["postal_code"] = df["postal_code"].astype(int).astype(str).str.zfill(5)

# 4. DUPLICATES
cols = [c for c in df.columns if c != "row_id"]
print("Duplicate rows:", df.duplicated(subset=cols).sum())
df = df.drop_duplicates(subset=cols)

# 5. FIX TEXT ENCODING PROBLEMS (the 'Â' in product names)
df["product_name"] = (df["product_name"].str.replace("\u00a0", " ")
                      .str.replace("Â", "").str.strip())

# 6. FIX DATES (day/month/year)
df["order_date"] = pd.to_datetime(df["order_date"], format="%d/%m/%Y")
df["ship_date"] = pd.to_datetime(df["ship_date"], format="%d/%m/%Y")

# 7. NEW COLUMNS
df["order_year"] = df["order_date"].dt.year
df["order_month"] = df["order_date"].dt.month
df["month_name"] = df["order_date"].dt.month_name()
df["order_quarter"] = df["order_date"].dt.quarter
df["ship_days"] = (df["ship_date"] - df["order_date"]).dt.days

# 8. VALIDATION
assert (df["ship_days"] >= 0).all(), "Ship date before order date found!"
assert (df["sales"] > 0).all(), "Non-positive sales found!"
print("\nCleaned shape:", df.shape)

# 9. SAVE CLEAN CSV + LOAD INTO MYSQL
df.to_csv("data/cleaned_superstore.csv", index=False)
df["order_date"] = df["order_date"].dt.date
df["ship_date"] = df["ship_date"].dt.date

engine = get_engine()
with engine.begin() as conn:
    conn.execute(text("TRUNCATE TABLE sales"))
df.to_sql("sales", engine, if_exists="append", index=False, chunksize=1000, method="multi")

with engine.connect() as conn:
    n = conn.execute(text("SELECT COUNT(*) FROM sales")).scalar()
print(f"Rows now in MySQL table 'sales': {n}")