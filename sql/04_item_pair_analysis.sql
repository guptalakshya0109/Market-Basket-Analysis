-- ====================================================================
-- Project: Market Basket Analysis Using Python, Oracle SQL & Power BI
-- Script: 04_item_pair_analysis.sql
-- Purpose: SQL Self-Join to Identify Product Pairs within the Same Transaction
-- Critical Parity Requirements:
--   1. BasketSize >= 2 (multi-item baskets only)
--   2. Strict canonical inequality (p1.ProductID < p2.ProductID) to avoid self-pairing and reversed duplicates
--   3. Deduplication per basket already enforced in FACT_TRANSACTIONS
-- Dialect: Oracle SQL
-- ====================================================================

-- 1. Create Summary Table or Materialized View of Product Pairs
CREATE OR REPLACE VIEW VW_PRODUCT_PAIRS_DETAIL AS
SELECT 
    f1.InvoiceNo,
    f1.ProductID AS ProductID_A,
    p1.ProductName AS Product_A,
    f2.ProductID AS ProductID_B,
    p2.ProductName AS Product_B,
    p1.ProductName || ' - ' || p2.ProductName AS Product_Pair
FROM FACT_TRANSACTIONS f1
JOIN FACT_TRANSACTIONS f2 
  ON f1.InvoiceNo = f2.InvoiceNo
 -- Alphabetical canonical ordering to prevent self-pairing (f1 <> f2) and reversed pairs (A-B vs B-A)
 AND f1.ProductID < f2.ProductID
JOIN DIM_PRODUCT p1 ON f1.ProductID = p1.ProductID
JOIN DIM_PRODUCT p2 ON f2.ProductID = p2.ProductID
WHERE f1.BasketSize >= 2;

-- 2. Aggregate Product Pair Counts
CREATE OR REPLACE VIEW VW_PRODUCT_PAIR_COUNTS AS
SELECT 
    Product_A,
    Product_B,
    Product_Pair,
    COUNT(DISTINCT InvoiceNo) AS Pair_Count
FROM VW_PRODUCT_PAIRS_DETAIL
GROUP BY Product_A, Product_B, Product_Pair
ORDER BY Pair_Count DESC;

-- Sample Query to retrieve Top 10 Product Pairs
SELECT Product_Pair, Pair_Count
FROM VW_PRODUCT_PAIR_COUNTS
WHERE ROWNUM <= 10;
