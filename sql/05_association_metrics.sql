-- ====================================================================
-- Project: Market Basket Analysis Using Python, Oracle SQL & Power BI
-- Script: 05_association_metrics.sql
-- Purpose: Calculate Support, Confidence, and Lift using Oracle SQL Analytical Functions
-- Formulas:
--   Support(A, B) = Count(Transactions with A and B) / Total Valid Multi-Item Transactions
--   Confidence(A -> B) = Support(A, B) / Support(A) = Count(A and B) / Count(A)
--   Lift(A -> B) = Confidence(A -> B) / Support(B) = (Count(A, B) * Total_Tx) / (Count(A) * Count(B))
-- Dialect: Oracle SQL
-- ====================================================================

CREATE OR REPLACE VIEW VW_ASSOCIATION_RULES AS
WITH TotalTx AS (
    -- Multi-item transactions eligible for MBA
    SELECT COUNT(DISTINCT InvoiceNo) AS Total_MBA_Transactions
    FROM FACT_TRANSACTIONS
    WHERE BasketSize >= 2
),
ItemFrequencies AS (
    -- Support count for each individual product
    SELECT 
        p.ProductName,
        COUNT(DISTINCT f.InvoiceNo) AS Item_Tx_Count
    FROM FACT_TRANSACTIONS f
    JOIN DIM_PRODUCT p ON f.ProductID = p.ProductID
    WHERE f.BasketSize >= 2
    GROUP BY p.ProductName
),
PairFrequencies AS (
    -- Support count for item pairs (both directions modeled for directional rules A -> B and B -> A)
    SELECT 
        p1.ProductName AS Antecedent,
        p2.ProductName AS Consequent,
        COUNT(DISTINCT f1.InvoiceNo) AS Pair_Tx_Count
    FROM FACT_TRANSACTIONS f1
    JOIN FACT_TRANSACTIONS f2 
      ON f1.InvoiceNo = f2.InvoiceNo 
     AND f1.ProductID <> f2.ProductID -- Directional evaluation
    JOIN DIM_PRODUCT p1 ON f1.ProductID = p1.ProductID
    JOIN DIM_PRODUCT p2 ON f2.ProductID = p2.ProductID
    WHERE f1.BasketSize >= 2
    GROUP BY p1.ProductName, p2.ProductName
)
SELECT 
    pf.Antecedent,
    pf.Consequent,
    pf.Antecedent || ' -> ' || pf.Consequent AS Rule_Name,
    pf.Pair_Tx_Count,
    ifa.Item_Tx_Count AS Antecedent_Count,
    ifc.Item_Tx_Count AS Consequent_Count,
    tt.Total_MBA_Transactions,
    -- Support(A, B)
    ROUND(pf.Pair_Tx_Count / tt.Total_MBA_Transactions, 6) AS Support,
    -- Confidence(A -> B) = Pair_Count / Antecedent_Count
    ROUND(pf.Pair_Tx_Count / ifa.Item_Tx_Count, 6) AS Confidence,
    -- Lift(A -> B) = (Pair_Count * Total_Tx) / (Antecedent_Count * Consequent_Count)
    ROUND(
        (pf.Pair_Tx_Count * tt.Total_MBA_Transactions) / (ifa.Item_Tx_Count * ifc.Item_Tx_Count), 
        4
    ) AS Lift
FROM PairFrequencies pf
JOIN ItemFrequencies ifa ON pf.Antecedent = ifa.ProductName
JOIN ItemFrequencies ifc ON pf.Consequent = ifc.ProductName
CROSS JOIN TotalTx tt
WHERE pf.Pair_Tx_Count >= 20 -- Minimum frequency filter
ORDER BY Lift DESC, Confidence DESC;
