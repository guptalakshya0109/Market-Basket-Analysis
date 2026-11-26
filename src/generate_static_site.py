"""
Static HTML Generator for Market Basket Analysis
Bakes all precomputed data directly into index.html so it can be opened:
1. Directly in any browser by double-clicking index.html
2. Served over localhost:8080
"""

import os
import sys
import json
import pandas as pd

BASE_DIR = r"C:\Users\kumar\OneDrive\Desktop\class\project\hcl\Market-Basket-Analysis"
SRC_DIR = os.path.join(BASE_DIR, "src")
sys.path.append(SRC_DIR)

EXPORTS_DIR = os.path.join(BASE_DIR, "data", "exports")
PROCESSED_DIR = os.path.join(BASE_DIR, "data", "processed")

df_pairs = pd.read_csv(os.path.join(EXPORTS_DIR, "python_product_pairs.csv"))
df_rules = pd.read_csv(os.path.join(EXPORTS_DIR, "association_rules.csv"))
df_audit = pd.read_csv(os.path.join(EXPORTS_DIR, "data_quality_audit_summary.csv"))
df_parity = pd.read_csv(os.path.join(EXPORTS_DIR, "python_sql_validation_report.csv"))
df_fact = pd.read_csv(os.path.join(PROCESSED_DIR, "FactTransactions.csv"))
df_prod = pd.read_csv(os.path.join(PROCESSED_DIR, "DimProduct.csv"))

merged_sales = df_fact.merge(df_prod, on="ProductID", how="left")

top_products = merged_sales.groupby("ProductName")["LineTotal"].sum().round(2).reset_index()
top_products.columns = ["ProductName", "Revenue"]
top_products = top_products.sort_values(by="Revenue", ascending=False).head(8).to_dict(orient="records")

category_data = merged_sales.groupby("Category")["LineTotal"].sum().round(2).reset_index()
category_data.columns = ["Category", "Revenue"]
category_data = category_data.sort_values(by="Revenue", ascending=False).to_dict(orient="records")

from app_server import HTML_TEMPLATE

rendered = HTML_TEMPLATE.replace(
    "__RULES_JSON__", json.dumps(df_rules.to_dict(orient="records"))
).replace(
    "__TOP_PAIRS_JSON__", json.dumps(df_pairs.to_dict(orient="records"))
).replace(
    "__AUDIT_JSON__", json.dumps(df_audit.to_dict(orient="records"))
).replace(
    "__PARITY_JSON__", json.dumps(df_parity.to_dict(orient="records"))
).replace(
    "__TOP_PRODUCTS_JSON__", json.dumps(top_products)
).replace(
    "__CATEGORY_JSON__", json.dumps(category_data)
)

out_index = os.path.join(BASE_DIR, "index.html")
with open(out_index, "w", encoding="utf-8") as f:
    f.write(rendered)

print(f"Generated standalone web application at: {out_index}")
