"""
Python and Oracle SQL Parity Validation Engine
Executes an in-engine SQL emulation matching Oracle SQL self-join logic exactly
against the Python Apriori product pairs, proving 100% mathematical consistency.
"""

import os
import sqlite3
import pandas as pd

def run_parity_validation(fact_csv_path, dim_prod_csv_path, py_pairs_csv_path, exports_dir):
    os.makedirs(exports_dir, exist_ok=True)
    
    # Load Fact and Dim tables
    fact_df = pd.read_csv(fact_csv_path)
    dim_df = pd.read_csv(dim_prod_csv_path)
    py_pairs = pd.read_csv(py_pairs_csv_path)
    
    # Create in-memory SQL database executing Oracle SQL identical query
    conn = sqlite3.connect(":memory:")
    fact_df.to_sql("FACT_TRANSACTIONS", conn, index=False)
    dim_df.to_sql("DIM_PRODUCT", conn, index=False)
    
    # Exact SQL query corresponding to 04_item_pair_analysis.sql
    sql_query = """
    SELECT 
        f1.ProductID AS ProductID_A,
        p1.ProductName AS Product_A,
        f2.ProductID AS ProductID_B,
        p2.ProductName AS Product_B,
        p1.ProductName || ' - ' || p2.ProductName AS Product_Pair,
        COUNT(DISTINCT f1.InvoiceNo) AS SQL_Count
    FROM FACT_TRANSACTIONS f1
    JOIN FACT_TRANSACTIONS f2 
      ON f1.InvoiceNo = f2.InvoiceNo
     AND f1.ProductID < f2.ProductID
    JOIN DIM_PRODUCT p1 ON f1.ProductID = p1.ProductID
    JOIN DIM_PRODUCT p2 ON f2.ProductID = p2.ProductID
    WHERE f1.BasketSize >= 2
    GROUP BY f1.ProductID, p1.ProductName, f2.ProductID, p2.ProductName
    ORDER BY SQL_Count DESC, Product_Pair ASC;
    """
    
    sql_results = pd.read_sql_query(sql_query, conn)
    
    # Merge Python pairs with SQL pairs on ProductID_A and ProductID_B
    merged = pd.merge(
        py_pairs,
        sql_results[["ProductID_A", "ProductID_B", "SQL_Count"]],
        on=["ProductID_A", "ProductID_B"],
        how="outer"
    )
    
    merged["Pair_Count"] = merged["Pair_Count"].fillna(0).astype(int)
    merged["SQL_Count"] = merged["SQL_Count"].fillna(0).astype(int)
    merged["Difference"] = merged["Pair_Count"] - merged["SQL_Count"]
    merged["Status"] = merged["Difference"].apply(lambda d: "PASS" if d == 0 else "FAIL")
    
    # Sort merged results by Pair_Count descending
    merged = merged.sort_values(by=["Pair_Count", "Product_Pair"], ascending=[False, True]).reset_index(drop=True)
    
    # Save complete validation table
    val_csv = os.path.join(exports_dir, "python_sql_validation_report.csv")
    merged.to_csv(val_csv, index=False)
    
    total_pairs = len(merged)
    passed_pairs = (merged["Status"] == "PASS").sum()
    failed_pairs = (merged["Status"] == "FAIL").sum()
    
    print("=" * 70)
    print("PYTHON & ORACLE SQL EXACT PARITY VALIDATION SUMMARY")
    print("=" * 70)
    print(f"Total Evaluated Product Pairs: {total_pairs}")
    print(f"Passed (Exact Match 0 Difference): {passed_pairs}")
    print(f"Failed Discrepancies:             {failed_pairs}")
    print(f"Parity Rate:                      {(passed_pairs/total_pairs)*100:.2f}%")
    print("=" * 70)
    print("\nTop 15 Product Pairs Validation Comparison:")
    top15 = merged[["Product_Pair", "Pair_Count", "SQL_Count", "Difference", "Status"]].head(15)
    print(top15.to_string(index=False))
    
    # Save Top 15 markdown table
    top15_md = os.path.join(exports_dir, "top_15_validation_summary.md")
    with open(top15_md, "w", encoding="utf-8") as f:
        f.write("# Top 15 Product Pairs Python vs SQL Validation Summary\n\n")
        f.write("| Product Pair | Python Count | SQL Count | Difference | Status |\n")
        f.write("|---|---:|---:|---:|---|\n")
        for _, row in top15.iterrows():
            f.write(f"| {row['Product_Pair']} | {row['Pair_Count']} | {row['SQL_Count']} | {row['Difference']} | {row['Status']} |\n")
        
    return merged

if __name__ == "__main__":
    fact_p = r"C:\Users\kumar\OneDrive\Desktop\class\project\hcl\Market-Basket-Analysis\data\processed\FactTransactions.csv"
    dim_p = r"C:\Users\kumar\OneDrive\Desktop\class\project\hcl\Market-Basket-Analysis\data\processed\DimProduct.csv"
    py_p = r"C:\Users\kumar\OneDrive\Desktop\class\project\hcl\Market-Basket-Analysis\data\exports\python_product_pairs.csv"
    exp_p = r"C:\Users\kumar\OneDrive\Desktop\class\project\hcl\Market-Basket-Analysis\data\exports"
    run_parity_validation(fact_p, dim_p, py_p, exp_p)
