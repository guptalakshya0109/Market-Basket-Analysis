-- ====================================================================
-- Project: Market Basket Analysis Using Python, Oracle SQL & Power BI
-- Script: 02_load_data.sql
-- Purpose: Documentation and SQL*Loader / External Table / INSERT scripts
-- Dialect: Oracle SQL
-- ====================================================================

/*
METHOD A: Using Oracle SQL Developer Import Wizard
1. Connect to Oracle Database schema.
2. In Connections Navigator, expand Tables -> right-click STG_RETAIL_TRANSACTIONS -> Import Data.
3. Select file: data/raw/retail_transactions_raw.csv (or data/processed/cleaned_transactions.csv).
4. Verify column mappings (Header row checked, Delimiter comma).
5. Click Next and Finish.

METHOD B: Using Oracle SQL*Loader (SQLLDR)
Save the following control specification as 'load_retail.ctl':
------------------------------------------------------------------------
LOAD DATA
INFILE 'retail_transactions_raw.csv'
INTO TABLE STG_RETAIL_TRANSACTIONS
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
TRAILING NULLCOLS
(
  InvoiceNo        CHAR(20),
  ProductID        CHAR(20),
  ProductName      CHAR(150),
  Category         CHAR(50),
  Quantity         DECIMAL EXTERNAL,
  UnitPrice        DECIMAL EXTERNAL,
  TransactionDate  CHAR(30),
  CustomerID       CHAR(20)
)
------------------------------------------------------------------------
Execute on CLI:
sqlldr userid=system/oracle@localhost:1521/XEPDB1 control=load_retail.ctl log=load_retail.log

METHOD C: Loading Cleaned Dimension and Fact CSVs directly into Star Schema
The cleaned dimensional datasets have been generated in:
- data/processed/DimProduct.csv
- data/processed/DimCustomer.csv
- data/processed/DimDate.csv
- data/processed/FactTransactions.csv
*/

-- Sample Verification Query after loading:
SELECT 'STG_RETAIL_TRANSACTIONS' AS TableName, COUNT(*) AS RecordCount FROM STG_RETAIL_TRANSACTIONS;
