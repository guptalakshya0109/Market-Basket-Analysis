# Power BI Desktop Implementation Guide
## Project: Market Basket Analysis Using Python, Oracle SQL & Power BI

This guide provides end-to-end instructions for assembling the interactive Power BI dashboard (`Market_Basket_Analysis.pbix`) using the generated star schema datasets and association metrics.

---

## 1. Data Model Architecture (Star Schema)

Load the four cleaned and pre-processed CSV tables from `data/processed/` and `data/exports/`:

1. **`FactTransactions.csv`** (Fact Table)
2. **`DimProduct.csv`** (Dimension Table)
3. **`DimCustomer.csv`** (Dimension Table)
4. **`DimDate.csv`** (Dimension Table)
5. **`python_product_pairs.csv`** (Association Pairs Table)
6. **`association_rules.csv`** (Apriori Rules Table)
7. **`data_quality_audit_summary.csv`** (Data Quality Governance Table)

### Model Relationships:
- **`FactTransactions[ProductID]`** $\rightarrow$ **`DimProduct[ProductID]`** (Many-to-One `*:1`, Single direction)
- **`FactTransactions[CustomerID]`** $\rightarrow$ **`DimCustomer[CustomerID]`** (Many-to-One `*:1`, Single direction)
- **`FactTransactions[DateKey]`** $\rightarrow$ **`DimDate[DateKey]`** (Many-to-One `*:1`, Single direction)

---

## 2. Core DAX Measures

Create a dedicated measures table or add these DAX measures to `FactTransactions`:

```dax
// 1. Total Transactions (Distinct Invoices)
Total Transactions = DISTINCTCOUNT(FactTransactions[InvoiceNo])

// 2. Total Cleaned Records
Total Clean Records = COUNTROWS(FactTransactions)

// 3. Total Unique Products
Total Products = DISTINCTCOUNT(FactTransactions[ProductID])

// 4. Total Customers (Excluding Guests)
Total Registered Customers = 
CALCULATE(
    DISTINCTCOUNT(FactTransactions[CustomerID]),
    FactTransactions[CustomerID] <> "CUST_GUEST"
)

// 5. Total Revenue
Total Revenue = SUM(FactTransactions[LineTotal])

// 6. Average Basket Size (Items per Transaction)
Average Basket Size = 
DIVIDE(
    SUM(FactTransactions[Quantity]),
    [Total Transactions],
    0
)

// 7. Average Order Value (AOV)
Average Order Value = 
DIVIDE(
    [Total Revenue],
    [Total Transactions],
    0
)

// 8. Single-Item Basket Percentage
Single Item Basket Pct = 
VAR SingleBaskets = 
    CALCULATE(
        DISTINCTCOUNT(FactTransactions[InvoiceNo]),
        FactTransactions[BasketSize] = 1
    )
RETURN
    DIVIDE(SingleBaskets, [Total Transactions], 0)

// 9. Multi-Item Basket Percentage (MBA Eligible)
Multi Item Basket Pct = 
VAR MultiBaskets = 
    CALCULATE(
        DISTINCTCOUNT(FactTransactions[InvoiceNo]),
        FactTransactions[BasketSize] >= 2
    )
RETURN
    DIVIDE(MultiBaskets, [Total Transactions], 0)

// 10. Top Pair Lift
Top Pair Lift = MAX(association_rules[lift])
```

---

## 3. Four Dashboard Pages Setup

### Page 1 – Executive Overview
- **Header:** Title: "Market Basket Analysis - Executive Overview", Date Slicer (`DimDate[FullDate]`), Category Slicer (`DimProduct[Category]`).
- **KPI Cards (Top Row):**
  1. `[Total Transactions]` (Display: 2,485)
  2. `[Total Revenue]` (Display: $62,458)
  3. `[Average Basket Size]` (Display: 3.11)
  4. `[Average Order Value]` (Display: $25.13)
  5. `[Total Products]` (Display: 23)
- **Visual 1 (Bar Chart):** Top 10 Selling Products by Revenue (`DimProduct[ProductName]` vs `[Total Revenue]`).
- **Visual 2 (Donut Chart):** Sales Revenue by Category (`DimProduct[Category]` vs `[Total Revenue]`).
- **Visual 3 (Column Chart):** Basket Size Distribution (`FactTransactions[BasketSize]` vs `[Total Transactions]`).

### Page 2 – Association Analysis
- **Header:** Title: "Association Rules & Co-Occurrence Intelligence".
- **Slicers:** Minimum Confidence Slider, Minimum Lift Slider, Product Slicer (`Product_A`).
- **Visual 1 (Horizontal Bar Chart):** Top 10 Product Pairs by Lift (`association_rules[rule_str]` vs `association_rules[lift]`).
- **Visual 2 (Scatter Plot):** Rule Landscape (`Support` on X-Axis, `Confidence` on Y-Axis, Bubble Size `Lift`, Tooltip `rule_str`).
- **Visual 3 (Table / Matrix):**
  - Columns: `Rule Name`, `Support`, `Confidence`, `Lift`, `Antecedent Count`, `Consequent Count`.

### Page 3 – Product Relationship Analysis
- **Header:** Title: "Product Affinity Matrix & Category Heatmap".
- **Visual 1 (Matrix Visual - Heatmap):**
  - Rows: `Product_A` (from `python_product_pairs`)
  - Columns: `Product_B` (from `python_product_pairs`)
  - Values: `Pair_Count`
  - Conditional Formatting: Background color gradient (White $\rightarrow$ Light Blue $\rightarrow$ Dark Navy).
- **Visual 2 (Decomposition Tree / Drill Down):**
  - Analyze: `Pair_Count`
  - Explain By: `Category_A` $\rightarrow$ `Product_A` $\rightarrow$ `Product_B`.

### Page 4 – Data Quality & Governance
- **Header:** Title: "Data Quality Audit & Parity Reconciliation".
- **KPI Cards:**
  1. Data Health Index: 94.48%
  2. Exact Row Duplicates Dropped: 114
  3. Negative Quantities Filtered: 147
  4. SQL vs Python Parity: 100.00% (253 / 253 PASS)
- **Visual 1 (Funnel Chart):** Cleansing Pipeline (Raw: 8,189 $\rightarrow$ Post-Deduplication: 8,075 $\rightarrow$ Valid Price/Qty: 7,865 $\rightarrow$ Final Cleaned: 7,737).
- **Visual 2 (Table):** Data Quality Audit Log (`data_quality_audit_summary.csv`).
- **Visual 3 (Table):** Python vs. Oracle SQL Top 15 Validation Table with Status column highlighted green (`PASS`).

---

## 4. Power BI Desktop File Notice
Because `.pbix` is a proprietary binary container format that cannot be compiled natively from a headless terminal without the Microsoft Power BI Desktop GUI client, all model definitions, data files, DAX code, and visual specifications are provided here for instant loading into Power BI Desktop.
