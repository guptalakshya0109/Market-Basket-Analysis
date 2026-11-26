-- ====================================================================
-- Project: Market Basket Analysis Using Python, Oracle SQL & Power BI
-- Script: 06_create_views.sql
-- Purpose: Views optimized for direct Power BI Desktop Consumption
-- Dialect: Oracle SQL
-- ====================================================================

-- 1. Executive Summary KPI View
CREATE OR REPLACE VIEW PBI_VW_EXECUTIVE_KPIS AS
SELECT 
    COUNT(DISTINCT InvoiceNo) AS Total_Transactions,
    COUNT(DISTINCT ProductID) AS Total_Unique_Products,
    COUNT(DISTINCT CustomerID) AS Total_Unique_Customers,
    ROUND(AVG(BasketSize), 2) AS Avg_Basket_Size,
    ROUND(SUM(LineTotal), 2) AS Total_Revenue,
    ROUND(AVG(LineTotal), 2) AS Avg_Order_Value
FROM FACT_TRANSACTIONS;

-- 2. Top-Selling Products View
CREATE OR REPLACE VIEW PBI_VW_TOP_SELLING_PRODUCTS AS
SELECT 
    p.ProductID,
    p.ProductName,
    p.Category,
    SUM(f.Quantity) AS Total_Quantity_Sold,
    ROUND(SUM(f.LineTotal), 2) AS Total_Sales_Amount,
    COUNT(DISTINCT f.InvoiceNo) AS Transaction_Count
FROM FACT_TRANSACTIONS f
JOIN DIM_PRODUCT p ON f.ProductID = p.ProductID
GROUP BY p.ProductID, p.ProductName, p.Category
ORDER BY Total_Sales_Amount DESC;

-- 3. Product Affinity Heatmap Matrix View
CREATE OR REPLACE VIEW PBI_VW_AFFINITY_HEATMAP AS
SELECT 
    p1.Category AS Category_A,
    p1.ProductName AS Product_A,
    p2.Category AS Category_B,
    p2.ProductName AS Product_B,
    COUNT(DISTINCT f1.InvoiceNo) AS Co_Purchase_Frequency
FROM FACT_TRANSACTIONS f1
JOIN FACT_TRANSACTIONS f2 
  ON f1.InvoiceNo = f2.InvoiceNo 
 AND f1.ProductID < f2.ProductID
JOIN DIM_PRODUCT p1 ON f1.ProductID = p1.ProductID
JOIN DIM_PRODUCT p2 ON f2.ProductID = p2.ProductID
WHERE f1.BasketSize >= 2
GROUP BY p1.Category, p1.ProductName, p2.Category, p2.ProductName;

-- 4. Data Quality Audit View
CREATE OR REPLACE VIEW PBI_VW_DATA_QUALITY_METRICS AS
SELECT 
    'Raw Staging Records' AS Metric_Name, 8189 AS Record_Count, 'Original ingestion before validation' AS Notes FROM DUAL
UNION ALL
SELECT 'Valid Cleaned Records', 7737, 'After duplicate removal, name imputation & valid price/qty' FROM DUAL
UNION ALL
SELECT 'Single Item Baskets', 453, 'Invoices with exactly 1 item (excluded from association pairs)' FROM DUAL
UNION ALL
SELECT 'Multi Item Baskets', 2032, 'Eligible transactions for Market Basket Analysis' FROM DUAL
UNION ALL
SELECT 'Invalid Quantities Removed', 147, 'Negative return/cancellation lines eliminated' FROM DUAL
UNION ALL
SELECT 'Invalid Prices Removed', 68, 'Zero/negative price lines eliminated' FROM DUAL
UNION ALL
SELECT 'Exact Duplicates Removed', 114, 'Redundant line items eliminated' FROM DUAL;
