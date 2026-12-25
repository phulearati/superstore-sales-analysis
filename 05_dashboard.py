import os
os.environ["DISABLE_SQLALCHEMY_CEXT_RUNTIME"] = "1"

import pandas as pd
import plotly.express as px
import streamlit as st
from config import get_engine

st.set_page_config(page_title="Superstore Sales Dashboard", page_icon="📊", layout="wide")

@st.cache_data(ttl=600)
def load_data():
    d = pd.read_sql("SELECT * FROM sales", get_engine())
    d["order_date"] = pd.to_datetime(d["order_date"])
    return d

df = load_data()

min_year = int(df["order_year"].min())
max_year = int(df["order_year"].max())

# ---------- Default filter values (set once) ----------
defaults = {
    "year_range": (min_year, max_year),
    "region": "All",
    "category": "All",
    "segment": "All",
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

def reset_filters():
    for k, v in defaults.items():
        st.session_state[k] = v

# ---------- Header ----------
st.title("📊 Superstore Sales Dashboard")
st.caption("Data Analysis Using Python, SQL and Statistics | Source: MySQL database superstore_db")

# ---------- Sidebar filters ----------
st.sidebar.header("🔎 Filters")

year_range = st.sidebar.slider("Year range", min_year, max_year, key="year_range")

def dropdown(label, col, key):
    options = ["All"] + sorted(df[col].unique().tolist())
    return st.sidebar.selectbox(label, options, key=key)

region = dropdown("Region", "region", "region")
category = dropdown("Category", "category", "category")
segment = dropdown("Segment", "segment", "segment")

st.sidebar.button("↺ Reset filters", on_click=reset_filters)

# ---------- Apply filters ----------
f = df[(df["order_year"] >= year_range[0]) & (df["order_year"] <= year_range[1])]
if region != "All":
    f = f[f["region"] == region]
if category != "All":
    f = f[f["category"] == category]
if segment != "All":
    f = f[f["segment"] == segment]

st.info(f"**Showing:** {year_range[0]}–{year_range[1]}  |  Region: {region}  |  "
        f"Category: {category}  |  Segment: {segment}  |  Rows: {len(f):,}")

if f.empty:
    st.warning("No data for the selected filters. Click 'Reset filters' in the sidebar.")
    st.stop()

# ---------- KPI cards ----------
orders = f["order_id"].nunique()
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Total Sales", f"${f['sales'].sum():,.0f}")
c2.metric("Orders", f"{orders:,}")
c3.metric("Customers", f"{f['customer_id'].nunique():,}")
c4.metric("Avg Order Value", f"${f['sales'].sum() / orders:,.0f}")
c5.metric("Avg Ship Days", f"{f['ship_days'].mean():.1f}")

st.divider()

def top_bar(col, n, title):
    d = f.groupby(col)["sales"].sum().nlargest(n).sort_values().reset_index()
    return px.bar(d, x="sales", y=col, orientation="h", title=title, text_auto=".2s")

# ---------- Row 1: trend ----------
monthly = (f.groupby(f["order_date"].dt.to_period("M").dt.to_timestamp())["sales"]
             .sum().reset_index())
st.plotly_chart(px.line(monthly, x="order_date", y="sales", markers=True,
                        title="Monthly Sales Trend"))

# ---------- Row 2 ----------
a, b, c = st.columns(3)
cat = f.groupby("category")["sales"].sum().reset_index()
a.plotly_chart(px.bar(cat, x="category", y="sales", color="category",
                      title="Sales by Category", text_auto=".2s"))
reg = f.groupby("region")["sales"].sum().reset_index()
b.plotly_chart(px.pie(reg, names="region", values="sales", hole=0.45, title="Region Share"))
seg = f.groupby("segment")["sales"].sum().reset_index()
c.plotly_chart(px.pie(seg, names="segment", values="sales", hole=0.45, title="Segment Share"))

# ---------- Row 3 ----------
d, e = st.columns(2)
d.plotly_chart(top_bar("sub_category", 10, "Top 10 Sub-Categories"))
e.plotly_chart(top_bar("state", 10, "Top 10 States"))

# ---------- Row 4 ----------
g, h = st.columns(2)
g.plotly_chart(top_bar("customer_name", 10, "Top 10 Customers"))
ship = f.groupby("ship_mode").agg(sales=("sales", "sum"),
                                  avg_days=("ship_days", "mean")).reset_index()
h.plotly_chart(px.bar(ship, x="ship_mode", y="sales", color="avg_days",
                      title="Ship Mode: Sales (color = avg ship days)"))

# ---------- Data table + download ----------
with st.expander("View filtered data"):
    st.dataframe(f.head(500))
st.download_button("Download filtered data (CSV)", f.to_csv(index=False), "filtered_sales.csv")