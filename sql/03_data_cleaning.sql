-- ====================================================================
-- Project: Market Basket Analysis Using Python, Oracle SQL & Power BI
-- Script: 03_data_cleaning.sql
-- Purpose: Data Quality Audit, Transformation, and Deduplication in Oracle SQL
-- Dialect: Oracle SQL
-- ====================================================================

-- 1. Identify Raw Data Quality Metrics in Staging
SELECT 
    COUNT(*) AS Total_Raw_Records,
    COUNT(DISTINCT InvoiceNo) AS Total_Invoices,
    SUM(CASE WHEN ProductName IS NULL THEN 1 ELSE 0 END) AS Missing_ProductNames,
    SUM(CASE WHEN CustomerID IS NULL THEN 1 ELSE 0 END) AS Missing_CustomerIDs,
    SUM(CASE WHEN Quantity <= 0 THEN 1 ELSE 0 END) AS Negative_Return_Quantities,
    SUM(CASE WHEN UnitPrice <= 0 THEN 1 ELSE 0 END) AS Zero_Invalid_Prices
FROM STG_RETAIL_TRANSACTIONS;

-- 2. Identify Exact Duplicate Transaction Rows
SELECT InvoiceNo, ProductID, ProductName, Quantity, UnitPrice, TransactionDate, CustomerID, COUNT(*) AS DupCount
FROM STG_RETAIL_TRANSACTIONS
GROUP BY InvoiceNo, ProductID, ProductName, Quantity, UnitPrice, TransactionDate, CustomerID
HAVING COUNT(*) > 1;

-- 3. Populate DIM_PRODUCT (Imputing missing names via self-lookup, positive unit price)
INSERT INTO DIM_PRODUCT (ProductID, ProductName, Category, UnitPrice)
WITH DistinctProducts AS (
    SELECT 
        ProductID,
        MAX(ProductName) AS ProductName,
        MAX(Category) AS Category,
        AVG(UnitPrice) AS UnitPrice
    FROM STG_RETAIL_TRANSACTIONS
    WHERE ProductName IS NOT NULL AND UnitPrice > 0
    GROUP BY ProductID
)
SELECT ProductID, ProductName, Category, ROUND(UnitPrice, 2)
FROM DistinctProducts
WHERE ProductID NOT IN (SELECT ProductID FROM DIM_PRODUCT);

-- 4. Populate DIM_CUSTOMER (Mapping NULL CustomerIDs to 'CUST_GUEST')
INSERT INTO DIM_CUSTOMER (CustomerID, CustomerType)
SELECT DISTINCT 
    NVL(CustomerID, 'CUST_GUEST') AS CustomerID,
    CASE WHEN CustomerID IS NULL THEN 'Guest' ELSE 'Registered' END AS CustomerType
FROM STG_RETAIL_TRANSACTIONS
WHERE NVL(CustomerID, 'CUST_GUEST') NOT IN (SELECT CustomerID FROM DIM_CUSTOMER);

-- 5. Populate DIM_DATE
INSERT INTO DIM_DATE (DateKey, FullDate, Year, Month, MonthName, Day, DayOfWeek, Quarter)
SELECT DISTINCT
    TO_NUMBER(TO_CHAR(TO_DATE(SUBSTR(TransactionDate, 1, 10), 'YYYY-MM-DD'), 'YYYYMMDD')) AS DateKey,
    TO_DATE(SUBSTR(TransactionDate, 1, 10), 'YYYY-MM-DD') AS FullDate,
    TO_NUMBER(TO_CHAR(TO_DATE(SUBSTR(TransactionDate, 1, 10), 'YYYY-MM-DD'), 'YYYY')) AS Year,
    TO_NUMBER(TO_CHAR(TO_DATE(SUBSTR(TransactionDate, 1, 10), 'YYYY-MM-DD'), 'MM')) AS Month,
    TO_CHAR(TO_DATE(SUBSTR(TransactionDate, 1, 10), 'YYYY-MM-DD'), 'Month') AS MonthName,
    TO_NUMBER(TO_CHAR(TO_DATE(SUBSTR(TransactionDate, 1, 10), 'YYYY-MM-DD'), 'DD')) AS Day,
    TO_CHAR(TO_DATE(SUBSTR(TransactionDate, 1, 10), 'YYYY-MM-DD'), 'Day') AS DayOfWeek,
    'Q' || TO_CHAR(TO_DATE(SUBSTR(TransactionDate, 1, 10), 'YYYY-MM-DD'), 'Q') AS Quarter
FROM STG_RETAIL_TRANSACTIONS
WHERE TransactionDate IS NOT NULL
  AND TO_NUMBER(TO_CHAR(TO_DATE(SUBSTR(TransactionDate, 1, 10), 'YYYY-MM-DD'), 'YYYYMMDD')) NOT IN (SELECT DateKey FROM DIM_DATE);

-- 6. Populate FACT_TRANSACTIONS with Aggregated Basket Lines
-- CRITICAL RULE: Deduplicate multiple scans of same item in the same invoice for basket modeling
INSERT INTO FACT_TRANSACTIONS (InvoiceNo, ProductID, CustomerID, DateKey, TransactionTime, Quantity, UnitPrice, LineTotal, BasketSize)
WITH ValidLines AS (
    SELECT 
        s.InvoiceNo,
        s.ProductID,
        NVL(s.CustomerID, 'CUST_GUEST') AS CustomerID,
        TO_NUMBER(TO_CHAR(TO_DATE(SUBSTR(s.TransactionDate, 1, 10), 'YYYY-MM-DD'), 'YYYYMMDD')) AS DateKey,
        TO_TIMESTAMP(s.TransactionDate, 'YYYY-MM-DD HH24:MI:SS') AS TransactionTime,
        SUM(s.Quantity) AS Quantity,
        AVG(s.UnitPrice) AS UnitPrice
    FROM STG_RETAIL_TRANSACTIONS s
    WHERE s.Quantity > 0 
      AND s.UnitPrice > 0
      AND s.ProductID IN (SELECT ProductID FROM DIM_PRODUCT)
    GROUP BY 
        s.InvoiceNo,
        s.ProductID,
        NVL(s.CustomerID, 'CUST_GUEST'),
        TO_NUMBER(TO_CHAR(TO_DATE(SUBSTR(s.TransactionDate, 1, 10), 'YYYY-MM-DD'), 'YYYYMMDD')),
        TO_TIMESTAMP(s.TransactionDate, 'YYYY-MM-DD HH24:MI:SS')
),
Baskets AS (
    SELECT 
        v.*,
        ROUND(v.Quantity * v.UnitPrice, 2) AS LineTotal,
        COUNT(v.ProductID) OVER(PARTITION BY v.InvoiceNo) AS BasketSize
    FROM ValidLines v
)
SELECT 
    InvoiceNo,
    ProductID,
    CustomerID,
    DateKey,
    TransactionTime,
    Quantity,
    UnitPrice,
    LineTotal,
    BasketSize
FROM Baskets;

COMMIT;
