-- ====================================================================
-- Project: Market Basket Analysis Using Python, Oracle SQL & Power BI
-- Script: 01_create_tables.sql
-- Purpose: Create relational schema for retail transactions and dimensions
-- Dialect: Oracle SQL (compatible with Oracle 11g/12c/18c/19c/21c/23c)
-- ====================================================================

-- Drop existing tables if re-running (Oracle safe drop idiom)
BEGIN
   EXECUTE IMMEDIATE 'DROP TABLE STG_RETAIL_TRANSACTIONS CASCADE CONSTRAINTS';
EXCEPTION WHEN OTHERS THEN IF SQLCODE != -942 THEN RAISE; END IF;
END;
/

BEGIN
   EXECUTE IMMEDIATE 'DROP TABLE FACT_TRANSACTIONS CASCADE CONSTRAINTS';
EXCEPTION WHEN OTHERS THEN IF SQLCODE != -942 THEN RAISE; END IF;
END;
/

BEGIN
   EXECUTE IMMEDIATE 'DROP TABLE DIM_PRODUCT CASCADE CONSTRAINTS';
EXCEPTION WHEN OTHERS THEN IF SQLCODE != -942 THEN RAISE; END IF;
END;
/

BEGIN
   EXECUTE IMMEDIATE 'DROP TABLE DIM_CUSTOMER CASCADE CONSTRAINTS';
EXCEPTION WHEN OTHERS THEN IF SQLCODE != -942 THEN RAISE; END IF;
END;
/

BEGIN
   EXECUTE IMMEDIATE 'DROP TABLE DIM_DATE CASCADE CONSTRAINTS';
EXCEPTION WHEN OTHERS THEN IF SQLCODE != -942 THEN RAISE; END IF;
END;
/

-- 1. Staging Table for Raw Ingestion
CREATE TABLE STG_RETAIL_TRANSACTIONS (
    InvoiceNo        VARCHAR2(20),
    ProductID        VARCHAR2(20),
    ProductName      VARCHAR2(150),
    Category         VARCHAR2(50),
    Quantity         NUMBER(10),
    UnitPrice        NUMBER(10, 2),
    TransactionDate  VARCHAR2(30),
    CustomerID       VARCHAR2(20)
);

-- 2. Dimension: Product
CREATE TABLE DIM_PRODUCT (
    ProductID        VARCHAR2(20) PRIMARY KEY,
    ProductName      VARCHAR2(150) NOT NULL,
    Category         VARCHAR2(50),
    UnitPrice        NUMBER(10, 2)
);

-- 3. Dimension: Customer
CREATE TABLE DIM_CUSTOMER (
    CustomerID       VARCHAR2(20) PRIMARY KEY,
    CustomerType     VARCHAR2(30) DEFAULT 'Registered'
);

-- 4. Dimension: Date
CREATE TABLE DIM_DATE (
    DateKey          NUMBER(8) PRIMARY KEY,
    FullDate         DATE NOT NULL,
    Year             NUMBER(4),
    Month            NUMBER(2),
    MonthName        VARCHAR2(20),
    Day              NUMBER(2),
    DayOfWeek        VARCHAR2(20),
    Quarter          VARCHAR2(5)
);

-- 5. Fact Table: Cleaned Retail Transactions
CREATE TABLE FACT_TRANSACTIONS (
    TransactionLineID NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    InvoiceNo         VARCHAR2(20) NOT NULL,
    ProductID         VARCHAR2(20) NOT NULL,
    CustomerID        VARCHAR2(20) NOT NULL,
    DateKey           NUMBER(8) NOT NULL,
    TransactionTime   TIMESTAMP,
    Quantity          NUMBER(10) NOT NULL,
    UnitPrice         NUMBER(10, 2) NOT NULL,
    LineTotal         NUMBER(12, 2) NOT NULL,
    BasketSize        NUMBER(6),
    CONSTRAINT FK_FACT_PROD FOREIGN KEY (ProductID) REFERENCES DIM_PRODUCT(ProductID),
    CONSTRAINT FK_FACT_CUST FOREIGN KEY (CustomerID) REFERENCES DIM_CUSTOMER(CustomerID),
    CONSTRAINT FK_FACT_DATE FOREIGN KEY (DateKey) REFERENCES DIM_DATE(DateKey)
);

CREATE INDEX IDX_FACT_INVOICE ON FACT_TRANSACTIONS(InvoiceNo);
CREATE INDEX IDX_FACT_PROD ON FACT_TRANSACTIONS(ProductID);

COMMIT;
