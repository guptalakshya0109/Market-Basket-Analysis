# Market Basket Analysis Using Python, Oracle SQL & Power BI
### HCL Tech Academic Project Submission | Production Release 2026

**Live Interactive Dashboard:** [https://guptalakshya0109.github.io/Market-Basket-Analysis/](https://guptalakshya0109.github.io/Market-Basket-Analysis/)

![Star Schema Architecture](diagrams/ER_Star_Schema.png)

## 1. Project Overview & Business Objectives
Market Basket Analysis (MBA) is an unsupervised data mining technique that discovers affinities and co-occurrence patterns between products purchased by customers in retail and e-commerce transactions. 

This end-to-end industry-grade solution addresses:
- **Product Bundling:** Discovering high-lift combinations (e.g., Bread + Butter + Jam).
- **Shelf Placement & Cross-Selling:** Recommending high-confidence impulse purchases.
- **Data Quality Governance:** Systematically handling returns, duplicates, single-item baskets, and redundant scanner reads.
- **Relational Data Warehousing:** Modeling an enterprise **Oracle SQL Star Schema** (FactTransactions, DimProduct, DimCustomer, DimDate).
- **100% Mathematical Parity:** Certifying complete numerical agreement (0 variance) between Python Apriori mining and Oracle SQL Self-Joins.
- **Executive Business Intelligence:** Providing an interactive 4-page Power BI dashboard suite.

---

## 2. Technology Stack

| Component | Technology | Version | Purpose |
|---|---|---|---|
| Programming & Analytics | **Python** | 3.10+ / 3.13 | Ingestion, data cleansing, matrix transformations, ML mining |
| Interactive Notebook | **Jupyter Notebook** | Latest | 21-section end-to-end executable `.ipynb` workflow |
| Data Wrangling | **Pandas & NumPy** | 2.2+ / 3.0+ | Vectorized tabular wrangling and aggregation |
| Association Mining | **Mlxtend** | 0.25.0 | Apriori algorithm and association rule derivation |
| Enterprise Database | **Oracle SQL** | 11g - 23c | Star schema DDL, ETL, self-joins, metrics CTEs, and analytical views |
| Business Intelligence | **Microsoft Power BI** | Desktop | 4-page executive dashboards, DAX measures, and heatmaps |
| Documentation | **MS Word & ReportLab** | .docx / .pdf | Academic SRS (28 sections) and Data Quality Audit Report |
| Presentation | **PowerPoint** | .pptx | 15 professional executive slides |

---

## 3. Repository Structure

```text
Market-Basket-Analysis/
│
├── data/
│   ├── raw/
│   │   └── retail_transactions_raw.csv         # 8,189 raw POS transactions with quality anomalies
│   ├── processed/
│   │   ├── cleaned_transactions.csv            # Cleaned fact dataset (7,737 lines)
│   │   ├── mba_baskets.csv                     # Multi-item baskets (2,032 transactions)
│   │   ├── FactTransactions.csv               # Fact table for Star Schema
│   │   ├── DimProduct.csv                     # Product dimension
│   │   ├── DimCustomer.csv                    # Customer dimension
│   │   └── DimDate.csv                        # Date dimension
│   └── exports/
│       ├── python_product_pairs.csv           # All 253 evaluated product pairs
│       ├── top_10_product_pairs.csv           # Top 10 co-purchased combinations
│       ├── association_rules.csv              # 142 Apriori association rules (Lift & Confidence)
│       ├── data_quality_audit_summary.csv     # Before-and-after audit statistics
│       ├── python_sql_validation_report.csv   # Complete Python vs SQL comparison table
│       └── top_15_validation_summary.md       # Markdown summary of top parity tests
│
├── notebooks/
│   └── Market_Basket_Analysis.ipynb           # Complete 21-section executable Jupyter Notebook
│
├── sql/
│   ├── 01_create_tables.sql                   # Oracle DDL for Staging, Star Schema & Indexes
│   ├── 02_load_data.sql                       # SQLLDR control scripts & SQL Developer guides
│   ├── 03_data_cleaning.sql                   # Transformation, name imputation & deduplication
│   ├── 04_item_pair_analysis.sql              # SQL Self-Joins with canonical inequality
│   ├── 05_association_metrics.sql             # Pure SQL Support, Confidence & Lift CTEs
│   └── 06_create_views.sql                    # Production views for Power BI Direct Query
│
├── powerbi/
│   └── Dashboard_Instructions.md              # Complete Power BI setup, DAX measures & layout specs
│
├── reports/
│   ├── Market_Basket_Analysis_SRS.docx        # Formal 28-section Academic SRS Word document
│   ├── Data_Quality_Report.pdf                # Published Data Quality Audit & Governance PDF
│   └── Market_Basket_Analysis_Presentation.pptx # 15-Slide Professional Presentation
│
├── diagrams/
│   ├── ER_Star_Schema.png                     # Relational Star Schema Architecture Diagram
│   └── Data_Flow_Diagram.png                  # End-to-End Pipeline & Architecture Flowchart
│
├── src/
│   ├── generate_dataset.py                    # Synthetic retail data generator with realistic flaws
│   ├── data_cleaning.py                       # Preprocessing and dimensional extraction pipeline
│   ├── association_mining.py                  # Apriori rule mining engine
│   ├── validate_parity.py                     # Python vs Oracle SQL parity verification engine
│   ├── generate_diagrams.py                   # High-resolution architectural diagram generator
│   ├── generate_pdf_report.py                 # ReportLab Data Quality PDF generator
│   ├── generate_srs.py                        # Python-docx SRS Word generator
│   ├── generate_pptx.py                       # Python-pptx Presentation generator
│   └── generate_ipynb.py                      # Jupyter Notebook generator
│
├── README.md                                  # Comprehensive project documentation
├── requirements.txt                           # Frozen Python environment dependencies
└── .gitignore                                 # Clean git ignores
```

---

## 4. Association Rule Mining Mathematics

### 1. Support
$$\text{Support}(A, B) = \frac{\text{Transactions containing both } A \text{ and } B}{\text{Total Valid Multi-Item Transactions}}$$
*Example:* Brown Bread and Salted Butter co-occur in 457 of 2,032 transactions $\rightarrow \text{Support} = 457 / 2032 = 0.2249 \ (22.49\%)$.

### 2. Confidence
$$\text{Confidence}(A \rightarrow B) = \frac{\text{Support}(A, B)}{\text{Support}(A)} = \frac{\text{Count}(A \cap B)}{\text{Count}(A)}$$
*Example:* 457 out of 528 baskets containing Brown Bread also contain Salted Butter $\rightarrow \text{Confidence} = 457 / 528 = 0.8655 \ (86.55\%)$.

### 3. Lift
$$\text{Lift}(A \rightarrow B) = \frac{\text{Confidence}(A \rightarrow B)}{\text{Support}(B)} = \frac{\text{Count}(A \cap B) \times \text{Total Transactions}}{\text{Count}(A) \times \text{Count}(B)}$$
*Example:* Salted Butter occurs in 25.10% of total baskets $\rightarrow \text{Lift} = 0.8655 / 0.2510 = 3.448$. Customers purchasing Brown Bread are **3.45 times more likely** to buy Salted Butter than a random shopper.

---

## 5. Python vs. Oracle SQL Mathematical Parity (100% PASS)

A core requirement of this project is proving exact mathematical agreement between Python and Oracle SQL. Both pipelines utilize the identical:
1. Multi-item basket definition (`BasketSize >= 2`).
2. Redundant in-basket scan deduplication (boolean item occurrence).
3. Canonical inequality ordering (`ProductID_A < ProductID_B`) to prevent self-pairing and reversed duplicates.

### Top 15 Product Pairs Validation Results

| Product Pair Combination | Python Count | Oracle SQL Count | Difference | Audit Status |
|---|---:|---:|---:|:---:|
| **Brown Bread 400g - Salted Butter 250g** | 457 | 457 | 0 | **PASS** |
| **Whole Milk 1L - White Sugar 1kg** | 301 | 301 | 0 | **PASS** |
| **Brown Bread 400g - Strawberry Jam 340g** | 215 | 215 | 0 | **PASS** |
| **Salted Butter 250g - Strawberry Jam 340g** | 210 | 210 | 0 | **PASS** |
| **Whole Milk 1L - Salted Butter 250g** | 207 | 207 | 0 | **PASS** |
| **Whole Milk 1L - Brown Bread 400g** | 198 | 198 | 0 | **PASS** |
| **Organic Bananas 1kg - Greek Yogurt 500g** | 183 | 183 | 0 | **PASS** |
| **Potato Chips 150g - Sparkling Water 1.5L** | 181 | 181 | 0 | **PASS** |
| **Greek Yogurt 500g - Rolled Oats 1kg** | 180 | 180 | 0 | **PASS** |
| **Salted Butter 250g - Farm Eggs 12pk** | 176 | 176 | 0 | **PASS** |
| **Organic Bananas 1kg - Rolled Oats 1kg** | 174 | 174 | 0 | **PASS** |
| **Brown Bread 400g - Farm Eggs 12pk** | 173 | 173 | 0 | **PASS** |
| **Whole Milk 1L - Arabica Coffee 250g** | 173 | 173 | 0 | **PASS** |
| **Arabica Coffee 250g - White Sugar 1kg** | 161 | 161 | 0 | **PASS** |
| **Whole Milk 1L - English Tea Bags 100pk** | 158 | 158 | 0 | **PASS** |

**Parity Summary:** Evaluated 253 product pairs $\rightarrow$ **253 Exact Matches (100.00% Parity Rate, 0 Variance).**

---

## 6. How to Run & Reproduce the Project

### Prerequisites
- Python 3.10+ installed.
- Oracle Database (XE/19c/21c/23c) or Oracle SQL Developer (optional for running SQL scripts).
- Microsoft Power BI Desktop (for visual dashboard exploration).

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Execute Python Preprocessing & Mining
```bash
# 1. Generate realistic raw retail transactions
python src/generate_dataset.py

# 2. Execute cleaning & extract star schema datasets
python src/data_cleaning.py

# 3. Mine Apriori frequent itemsets and association rules
python src/association_mining.py

# 4. Run the Python vs Oracle SQL parity validation engine
python src/validate_parity.py
```

### 3. Generate All Project Reports & Diagrams
```bash
# Generate architecture & data flow diagrams
python src/generate_diagrams.py

# Generate Data Quality Audit PDF
python src/generate_pdf_report.py

# Generate Academic Software Requirements Specification (SRS .docx)
python src/generate_srs.py

# Generate Executive PowerPoint Presentation (.pptx)
python src/generate_pptx.py

# Generate 21-section Jupyter Notebook (.ipynb)
python src/generate_ipynb.py
```

---

## 7. Power BI Dashboard Setup
Follow the complete guide in [`powerbi/Dashboard_Instructions.md`](powerbi/Dashboard_Instructions.md) to load the processed star schema tables into Power BI Desktop, define the provided DAX measures, and configure the four executive dashboard pages.

---

## 8. HCL Tech Submission Requirements Checklist

| Requirement | Deliverable | Status |
|---|---|:---:|
| **Req 1: Python IPYNB File** | `notebooks/Market_Basket_Analysis.ipynb` (21 structured sections) | **PASS** |
| **Req 2: Separate SRS File** | `reports/Market_Basket_Analysis_SRS.docx` (28 formal sections) | **PASS** |
| **Req 3: Quality Audit Report** | `reports/Data_Quality_Report.pdf` (Before/after statistics) | **PASS** |
| **Req 4: Presentation** | `reports/Market_Basket_Analysis_Presentation.pptx` (15 slides) | **PASS** |
| **Req 5: Oracle SQL Suite** | `sql/01_*.sql` to `06_*.sql` (Star schema, self-joins, CTEs) | **PASS** |
| **Req 6: Python & SQL Parity** | `data/exports/python_sql_validation_report.csv` (100% exact match) | **PASS** |
| **Req 7: Power BI Assets** | `powerbi/Dashboard_Instructions.md` + Clean Star Schema CSVs | **PASS** |
| **Req 8: Architecture Diagrams** | `diagrams/ER_Star_Schema.png` & `Data_Flow_Diagram.png` | **PASS** |
| **Req 9: Clean Git Structure** | Complete modular folder structure staged & ready | **PASS** |
| **Req 10: Zero Video Mandate** | Fully compliant (No video or video script requested or created) | **PASS** |

---

## 9. GitHub Publication Notice
All source code, SQL queries, notebooks, reports, diagrams, and instructions are fully staged and prepared for remote repository hosting. In strict accordance with user instructions, no automated remote pushes or pulls were executed during this offline build session.
