"""
Synthetic Retail/Grocery Dataset Generator for Market Basket Analysis
Generates realistic retail transaction dataset with documented quality issues:
- Missing product names / descriptions
- Duplicate transaction lines
- Single-item baskets
- Rare products
- Invalid or negative quantities (returns/cancellations)
- Missing customer identifiers (guest checkouts)
- Repeated products within the same basket
"""

import os
import random
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

def generate_retail_dataset(output_path, num_transactions=2500, seed=42):
    np.random.seed(seed)
    random.seed(seed)

    # Core grocery products & categories
    catalog = [
        {"id": "P101", "name": "Whole Milk 1L", "category": "Dairy", "price": 2.50},
        {"id": "P102", "name": "Brown Bread 400g", "category": "Bakery", "price": 1.80},
        {"id": "P103", "name": "Salted Butter 250g", "category": "Dairy", "price": 3.20},
        {"id": "P104", "name": "Farm Eggs 12pk", "category": "Dairy", "price": 4.10},
        {"id": "P105", "name": "Cheddar Cheese 200g", "category": "Dairy", "price": 3.90},
        {"id": "P106", "name": "Organic Bananas 1kg", "category": "Produce", "price": 1.95},
        {"id": "P107", "name": "Crisp Apples 1kg", "category": "Produce", "price": 2.80},
        {"id": "P108", "name": "Arabica Coffee 250g", "category": "Beverages", "price": 6.50},
        {"id": "P109", "name": "English Tea Bags 100pk", "category": "Beverages", "price": 4.20},
        {"id": "P110", "name": "White Sugar 1kg", "category": "Baking", "price": 1.40},
        {"id": "P111", "name": "Flour All Purpose 1kg", "category": "Baking", "price": 1.50},
        {"id": "P112", "name": "Greek Yogurt 500g", "category": "Dairy", "price": 2.95},
        {"id": "P113", "name": "Rolled Oats 1kg", "category": "Breakfast", "price": 2.60},
        {"id": "P114", "name": "Strawberry Jam 340g", "category": "Pantry", "price": 2.40},
        {"id": "P115", "name": "Peanut Butter 400g", "category": "Pantry", "price": 3.10},
        {"id": "P116", "name": "Potato Chips 150g", "category": "Snacks", "price": 1.75},
        {"id": "P117", "name": "Dark Chocolate 100g", "category": "Snacks", "price": 2.25},
        {"id": "P118", "name": "Sparkling Water 1.5L", "category": "Beverages", "price": 1.20},
        {"id": "P119", "name": "Orange Juice 1L", "category": "Beverages", "price": 2.85},
        {"id": "P120", "name": "Toilet Paper 6pk", "category": "Household", "price": 5.50},
        # Rare items (long tail)
        {"id": "P901", "name": "Artisanal Truffle Oil 100ml", "category": "Gourmet", "price": 24.50},
        {"id": "P902", "name": "Imported Saffron 1g", "category": "Gourmet", "price": 18.00},
        {"id": "P903", "name": "Organic Quinoa 500g", "category": "Health", "price": 5.90},
    ]

    bundles = [
        ["P102", "P103", "P101"], # Bread, Butter, Milk
        ["P108", "P110", "P101"], # Coffee, Sugar, Milk
        ["P109", "P101", "P110"], # Tea, Milk, Sugar
        ["P102", "P114", "P103"], # Bread, Jam, Butter
        ["P104", "P102", "P103"], # Eggs, Bread, Butter
        ["P112", "P106", "P113"], # Yogurt, Bananas, Oats
        ["P116", "P118"],         # Chips, Sparkling Water
    ]

    start_date = datetime(2025, 1, 1, 8, 30)
    customer_ids = [f"CUST{str(i).zfill(4)}" for i in range(1001, 1401)] # 400 distinct customers

    records = []

    for t_idx in range(1, num_transactions + 1):
        invoice_no = f"INV{str(t_idx).zfill(5)}"
        tx_date = start_date + timedelta(minutes=int(t_idx * 15 + random.randint(0, 45)))
        
        # 10% guest checkout (missing CustomerID)
        customer_id = None if random.random() < 0.10 else random.choice(customer_ids)

        r_type = random.random()
        basket_items = []

        if r_type < 0.18:
            p = random.choice(catalog)
            basket_items.append(p)
        elif r_type < 0.60:
            bundle = random.choice(bundles)
            for pid in bundle:
                p = next(x for x in catalog if x["id"] == pid)
                basket_items.append(p)
            extra_n = random.randint(0, 2)
            if extra_n > 0:
                extras = random.sample([x for x in catalog if x["id"] not in bundle], extra_n)
                basket_items.extend(extras)
        else:
            basket_size = random.randint(2, 5)
            pop_weights = [0.08]*7 + [0.06]*13 + [0.005]*3
            pop_weights = [w / sum(pop_weights) for w in pop_weights]
            chosen_indices = np.random.choice(len(catalog), size=basket_size, replace=False, p=pop_weights)
            basket_items = [catalog[i] for i in chosen_indices]

        for item in basket_items:
            qty = random.randint(1, 4)
            unit_price = item["price"]
            p_name = item["name"]

            if random.random() < 0.018:
                qty = -random.randint(1, 3)

            if random.random() < 0.015:
                p_name = None

            if random.random() < 0.008:
                unit_price = 0.0

            records.append({
                "InvoiceNo": invoice_no,
                "ProductID": item["id"],
                "ProductName": p_name,
                "Category": item["category"],
                "Quantity": qty,
                "UnitPrice": unit_price,
                "TransactionDate": tx_date.strftime("%Y-%m-%d %H:%M:%S"),
                "CustomerID": customer_id
            })

            if random.random() < 0.025:
                records.append({
                    "InvoiceNo": invoice_no,
                    "ProductID": item["id"],
                    "ProductName": p_name,
                    "Category": item["category"],
                    "Quantity": random.randint(1, 2),
                    "UnitPrice": unit_price,
                    "TransactionDate": tx_date.strftime("%Y-%m-%d %H:%M:%S"),
                    "CustomerID": customer_id
                })

        if random.random() < 0.020 and len(basket_items) > 0:
            records.append(records[-1].copy())

    df = pd.DataFrame(records)
    df.to_csv(output_path, index=False)
    print(f"Generated raw retail dataset with {len(df)} records at: {output_path}")
    return df

if __name__ == "__main__":
    out_dir = r"C:\Users\kumar\OneDrive\Desktop\class\project\hcl\Market-Basket-Analysis\data\raw"
    os.makedirs(out_dir, exist_ok=True)
    out_file = os.path.join(out_dir, "retail_transactions_raw.csv")
    generate_retail_dataset(out_file)
