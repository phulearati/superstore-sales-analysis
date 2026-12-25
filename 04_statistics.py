import os
os.environ["DISABLE_SQLALCHEMY_CEXT_RUNTIME"] = "1"

import numpy as np
import pandas as pd
from scipy import stats
from config import get_engine

df = pd.read_sql("SELECT * FROM sales", get_engine())
out = []

def log(t=""):
    print(t); out.append(str(t))

def verdict(p):
    return "SIGNIFICANT (p < 0.05)" if p < 0.05 else "NOT significant (p >= 0.05)"

s = df["sales"]

log("=== 1. DESCRIPTIVE STATISTICS ===")
log(s.describe().round(2).to_string())
log(f"Median: {s.median():.2f} | Skewness: {s.skew():.2f} | Kurtosis: {s.kurtosis():.2f}")

log("\n=== 2. 95% CONFIDENCE INTERVAL FOR MEAN SALES ===")
lo, hi = stats.t.interval(0.95, len(s) - 1, loc=s.mean(), scale=stats.sem(s))
log(f"Mean = {s.mean():.2f}, 95% CI = ({lo:.2f}, {hi:.2f})")

log("\n=== 3. OUTLIERS (IQR METHOD) ===")
q1, q3 = s.quantile([0.25, 0.75]); upper = q3 + 1.5 * (q3 - q1)
n_out = int((s > upper).sum())
log(f"Upper fence = {upper:.2f}; outliers = {n_out} ({100*n_out/len(s):.1f}% of rows)")

log("\n=== 4. NORMALITY (Shapiro-Wilk on 5000 sample) ===")
stat, p = stats.shapiro(s.sample(min(5000, len(s)), random_state=42))
log(f"W = {stat:.4f}, p = {p:.4g} -> {'Normal' if p >= 0.05 else 'NOT normal (right skewed)'}")
log(f"Skewness after log transform: {np.log1p(s).skew():.2f}")

log("\n=== 5. ANOVA + KRUSKAL-WALLIS: Sales across Segments ===")
groups = [g["sales"].values for _, g in df.groupby("segment")]
f, p = stats.f_oneway(*groups)
h, p2 = stats.kruskal(*groups)
log(f"ANOVA F = {f:.3f}, p = {p:.4g} -> {verdict(p)}")
log(f"Kruskal-Wallis H = {h:.3f}, p = {p2:.4g} -> {verdict(p2)}")

log("\n=== 6. ANOVA: Sales across Categories ===")
groups = [g["sales"].values for _, g in df.groupby("category")]
f, p = stats.f_oneway(*groups)
log(f"F = {f:.3f}, p = {p:.4g} -> {verdict(p)}")

log("\n=== 7. WELCH T-TEST: Consumer vs Corporate (log sales) ===")
a = np.log1p(df.loc[df["segment"] == "Consumer", "sales"])
b = np.log1p(df.loc[df["segment"] == "Corporate", "sales"])
t, p = stats.ttest_ind(a, b, equal_var=False)
log(f"t = {t:.3f}, p = {p:.4g} -> {verdict(p)}")

log("\n=== 8. CHI-SQUARE: Ship Mode vs Segment ===")
chi2, p, dof, _ = stats.chi2_contingency(pd.crosstab(df["ship_mode"], df["segment"]))
log(f"Chi2 = {chi2:.3f}, dof = {dof}, p = {p:.4g} -> {verdict(p)}")

log("\n=== 9. CORRELATION: Sales vs Ship Days (Spearman) ===")
rho, p = stats.spearmanr(df["sales"], df["ship_days"])
log(f"rho = {rho:.4f}, p = {p:.4g} -> {verdict(p)}")

os.makedirs("outputs", exist_ok=True)
with open("outputs/statistics_results.txt", "w", encoding="utf-8") as fh:
    fh.write("\n".join(out))
print("\nSaved to outputs/statistics_results.txt")