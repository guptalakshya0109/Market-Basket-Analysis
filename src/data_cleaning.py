"""
Data Cleaning and Preprocessing Pipeline for Market Basket Analysis
Implements industry-standard retail transaction cleaning and validation:
- Preserves raw audit trail
- Handles missing values, duplicates, and returns
- Normalizes single-item baskets and rare items
- Deduplicates products per basket for Apriori and SQL validation parity
"""

import os
import pandas as pd
import numpy as np

def clean_retail_data(raw_csv_path, processed_dir, exports_dir, min_item_freq=15):
    os.makedirs(processed_dir, exist_ok=True)
    os.makedirs(exports_dir, exist_ok=True)
    
    raw_df = pd.read_csv(raw_csv_path)
    audit_metrics = {
        "total_raw_records": len(raw_df),
        "total_raw_transactions": raw_df["InvoiceNo"].nunique(),
        "missing_product_names": int(raw_df["ProductName"].isna().sum()),
        "missing_customer_ids": int(raw_df["CustomerID"].isna().sum()),
        "invalid_negative_quantities": int((raw_df["Quantity"] <= 0).sum()),
        "invalid_zero_unit_prices": int((raw_df["UnitPrice"] <= 0).sum()),
    }
    
    # Step 1: Remove exact duplicate rows
    dups_exact = int(raw_df.duplicated().sum())
    audit_metrics["exact_duplicate_rows"] = dups_exact
    df = raw_df.drop_duplicates().copy()
    
    # Step 2: Impute missing product names from known ProductID lookup
    id_name_map = df.dropna(subset=["ProductName"]).groupby("ProductID")["ProductName"].first().to_dict()
    id_cat_map = df.dropna(subset=["Category"]).groupby("ProductID")["Category"].first().to_dict()
    df["ProductName"] = df["ProductName"].fillna(df["ProductID"].map(id_name_map))
    df["Category"] = df["Category"].fillna(df["ProductID"].map(id_cat_map))
    
    unresolved_names = int(df["ProductName"].isna().sum())
    audit_metrics["unresolved_product_names"] = unresolved_names
    df = df.dropna(subset=["ProductName"]).copy()
    
    # Step 3: Handle guest customer checkouts (retain records, flag as Guest)
    df["CustomerID"] = df["CustomerID"].fillna("CUST_GUEST")
    
    # Step 4: Filter out invalid / return quantities and non-positive prices
    df_valid_qty_price = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)].copy()
    audit_metrics["records_after_valid_qty_price"] = len(df_valid_qty_price)
    
    # Step 5: Deduplicate repeated products in the same basket for basket analysis
    basket_line_counts = df_valid_qty_price.groupby(["InvoiceNo", "ProductID"]).size()
    audit_metrics["repeated_product_in_same_basket"] = int((basket_line_counts > 1).sum())
    
    df_cleaned_lines = df_valid_qty_price.groupby(["InvoiceNo", "ProductID", "ProductName", "Category", "TransactionDate", "CustomerID"], as_index=False).agg({
        "Quantity": "sum",
        "UnitPrice": "mean"
    })
    
    df_cleaned_lines["LineTotal"] = (df_cleaned_lines["Quantity"] * df_cleaned_lines["UnitPrice"]).round(2)
    
    # Step 6: Identify basket sizes (single-item baskets vs multi-item baskets)
    basket_sizes = df_cleaned_lines.groupby("InvoiceNo")["ProductID"].nunique().rename("BasketSize")
    df_cleaned_lines = df_cleaned_lines.merge(basket_sizes, on="InvoiceNo", how="left")
    
    audit_metrics["single_item_baskets"] = int((basket_sizes == 1).sum())
    audit_metrics["multi_item_baskets"] = int((basket_sizes > 1).sum())
    audit_metrics["total_cleaned_transactions"] = int(len(basket_sizes))
    
    # Step 7: Identify rare products across the transaction dataset
    product_tx_counts = df_cleaned_lines.groupby("ProductID")["InvoiceNo"].nunique().rename("TxFrequency")
    df_cleaned_lines = df_cleaned_lines.merge(product_tx_counts, on="ProductID", how="left")
    df_cleaned_lines["IsRareProduct"] = df_cleaned_lines["TxFrequency"] < min_item_freq
    audit_metrics["rare_product_count"] = int((product_tx_counts < min_item_freq).sum())
    
    # Step 8: Multi-item filtered dataset for Market Basket Analysis (association rules require >= 2 items)
    df_mba_baskets = df_cleaned_lines[df_cleaned_lines["BasketSize"] >= 2].copy()
    
    # Filter out rare items for association model if configured
    df_mba_eligible = df_mba_baskets[~df_mba_baskets["IsRareProduct"]].copy()
    
    # Recalculate basket size after removing rare items to ensure >= 2 items still hold
    valid_after_rare = df_mba_eligible.groupby("InvoiceNo")["ProductID"].nunique()
    valid_tx_ids = valid_after_rare[valid_after_rare >= 2].index
    df_final_mba = df_mba_eligible[df_mba_eligible["InvoiceNo"].isin(valid_tx_ids)].copy()
    
    audit_metrics["final_mba_transactions"] = int(df_final_mba["InvoiceNo"].nunique())
    audit_metrics["final_mba_records"] = len(df_final_mba)
    audit_metrics["final_cleaned_records"] = len(df_cleaned_lines)
    
    # Export clean files
    cleaned_csv = os.path.join(processed_dir, "cleaned_transactions.csv")
    mba_csv = os.path.join(processed_dir, "mba_baskets.csv")
    audit_csv = os.path.join(exports_dir, "data_quality_audit_summary.csv")
    
    df_cleaned_lines.to_csv(cleaned_csv, index=False)
    df_final_mba.to_csv(mba_csv, index=False)
    
    audit_df = pd.DataFrame(list(audit_metrics.items()), columns=["Metric", "Value"])
    audit_df.to_csv(audit_csv, index=False)
    
    # Export Dimension Tables for Power BI Star Schema
    # DimProduct
    dim_product = df_cleaned_lines[["ProductID", "ProductName", "Category", "UnitPrice"]].drop_duplicates("ProductID").copy()
    dim_product.to_csv(os.path.join(processed_dir, "DimProduct.csv"), index=False)
    
    # DimCustomer
    dim_customer = df_cleaned_lines[["CustomerID"]].drop_duplicates().copy()
    dim_customer["CustomerType"] = dim_customer["CustomerID"].apply(lambda x: "Guest" if x == "CUST_GUEST" else "Registered")
    dim_customer.to_csv(os.path.join(processed_dir, "DimCustomer.csv"), index=False)
    
    # DimDate
    dates = pd.to_datetime(df_cleaned_lines["TransactionDate"].str[:10].unique())
    dim_date = pd.DataFrame({
        "DateKey": dates.strftime("%Y%m%d"),
        "FullDate": dates,
        "Year": dates.year,
        "Month": dates.month,
        "MonthName": dates.strftime("%B"),
        "Day": dates.day,
        "DayOfWeek": dates.strftime("%A"),
        "Quarter": "Q" + dates.quarter.astype(str)
    })
    dim_date.to_csv(os.path.join(processed_dir, "DimDate.csv"), index=False)
    
    # FactTransactions
    fact_tx = df_cleaned_lines[["InvoiceNo", "ProductID", "CustomerID", "TransactionDate", "Quantity", "UnitPrice", "LineTotal", "BasketSize"]].copy()
    fact_tx["DateKey"] = pd.to_datetime(fact_tx["TransactionDate"].str[:10]).dt.strftime("%Y%m%d")
    fact_tx.to_csv(os.path.join(processed_dir, "FactTransactions.csv"), index=False)
    
    print("Data cleaning completed successfully.")
    for k, v in audit_metrics.items():
        print(f"  {k}: {v}")
        
    return df_cleaned_lines, df_final_mba, audit_metrics

if __name__ == "__main__":
    raw_path = r"C:\Users\kumar\OneDrive\Desktop\class\project\hcl\Market-Basket-Analysis\data\raw\retail_transactions_raw.csv"
    proc_dir = r"C:\Users\kumar\OneDrive\Desktop\class\project\hcl\Market-Basket-Analysis\data\processed"
    exp_dir = r"C:\Users\kumar\OneDrive\Desktop\class\project\hcl\Market-Basket-Analysis\data\exports"
    clean_retail_data(raw_path, proc_dir, exp_dir)
