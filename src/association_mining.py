"""
Apriori Association Rule Mining & SQL Parity Generator
Calculates:
- Item pair frequencies (for SQL self-join parity)
- Support, Confidence, Lift
- Exports top rules, pair counts, and validation datasets
"""

import os
import pandas as pd
import numpy as np
from itertools import combinations
from mlxtend.frequent_patterns import apriori, association_rules

def run_market_basket_analysis(mba_csv_path, exports_dir):
    os.makedirs(exports_dir, exist_ok=True)
    df = pd.read_csv(mba_csv_path)
    
    total_mba_tx = df["InvoiceNo"].nunique()
    print(f"Total MBA multi-item transactions: {total_mba_tx}")
    
    # Map ProductID to ProductName
    id_to_name = df.drop_duplicates("ProductID").set_index("ProductID")["ProductName"].to_dict()
    
    # 1. Product-Pair frequency calculation based on canonical ProductID ordering (A.ProductID < B.ProductID)
    basket_groups = df.groupby("InvoiceNo")["ProductID"].apply(lambda s: sorted(list(set(s))))
    
    pair_counts = {}
    for pids in basket_groups:
        if len(pids) >= 2:
            for pid_a, pid_b in combinations(pids, 2):
                pair = (pid_a, pid_b) if pid_a < pid_b else (pid_b, pid_a)
                pair_counts[pair] = pair_counts.get(pair, 0) + 1
                
    pair_rows = []
    for (pid_a, pid_b), cnt in pair_counts.items():
        name_a = id_to_name[pid_a]
        name_b = id_to_name[pid_b]
        support_pair = cnt / total_mba_tx
        pair_rows.append({
            "ProductID_A": pid_a,
            "Product_A": name_a,
            "ProductID_B": pid_b,
            "Product_B": name_b,
            "Product_Pair": f"{name_a} - {name_b}",
            "Pair_Count": cnt,
            "Support": round(support_pair, 6)
        })
        
    df_pairs = pd.DataFrame(pair_rows).sort_values(by=["Pair_Count", "Product_Pair"], ascending=[False, True]).reset_index(drop=True)
    pair_csv = os.path.join(exports_dir, "python_product_pairs.csv")
    df_pairs.to_csv(pair_csv, index=False)
    print(f"Computed {len(df_pairs)} distinct product pairs. Top pair: {df_pairs.iloc[0]['Product_Pair']} with count {df_pairs.iloc[0]['Pair_Count']}")
    
    # 2. One-hot encoding matrix for Mlxtend Apriori
    basket_matrix = df.groupby(["InvoiceNo", "ProductName"])["Quantity"].sum().unstack().fillna(0)
    basket_encoded = basket_matrix.map(lambda x: True if x > 0 else False)
    
    # Frequent itemsets with min_support = 0.015 (1.5%)
    frequent_itemsets = apriori(basket_encoded, min_support=0.015, use_colnames=True)
    frequent_itemsets["length"] = frequent_itemsets["itemsets"].apply(lambda x: len(x))
    
    # Association rules with min_threshold for confidence = 0.15
    rules = association_rules(frequent_itemsets, metric="confidence", min_threshold=0.15)
    
    # Add human readable string representations
    rules["antecedents_str"] = rules["antecedents"].apply(lambda x: ", ".join(sorted(list(x))))
    rules["consequents_str"] = rules["consequents"].apply(lambda x: ", ".join(sorted(list(x))))
    rules["rule_str"] = rules["antecedents_str"] + " -> " + rules["consequents_str"]
    
    # Format and round metrics
    rules["support"] = rules["support"].round(6)
    rules["confidence"] = rules["confidence"].round(6)
    rules["lift"] = rules["lift"].round(4)
    rules["leverage"] = rules["leverage"].round(6)
    rules["conviction"] = rules["conviction"].round(4)
    
    # Sort by lift descending
    rules_sorted = rules.sort_values(by=["lift", "confidence"], ascending=[False, False]).reset_index(drop=True)
    rules_csv = os.path.join(exports_dir, "association_rules.csv")
    rules_sorted.to_csv(rules_csv, index=False)
    print(f"Generated {len(rules_sorted)} association rules.")
    
    # Top 10 product pairs table
    top10_pairs = df_pairs.head(10).copy()
    top10_pairs.to_csv(os.path.join(exports_dir, "top_10_product_pairs.csv"), index=False)
    
    return df_pairs, rules_sorted

if __name__ == "__main__":
    mba_path = r"C:\Users\kumar\OneDrive\Desktop\class\project\hcl\Market-Basket-Analysis\data\processed\mba_baskets.csv"
    exp_dir = r"C:\Users\kumar\OneDrive\Desktop\class\project\hcl\Market-Basket-Analysis\data\exports"
    run_market_basket_analysis(mba_path, exp_dir)
