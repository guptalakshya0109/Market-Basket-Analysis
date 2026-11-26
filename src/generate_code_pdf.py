"""
Source Code & Technical Implementation PDF Generator
Compiles all project source code, Python modules, and Oracle SQL scripts into
a professionally styled PDF document: reports/Market_Basket_Analysis_Code.pdf
"""

import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, HRFlowable, Preformatted
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

def generate_code_pdf(base_dir, output_pdf_path):
    os.makedirs(os.path.dirname(output_pdf_path), exist_ok=True)
    doc = SimpleDocTemplate(
        output_pdf_path,
        pagesize=letter,
        rightMargin=36, leftMargin=36,
        topMargin=36, bottomMargin=36
    )
    
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=24,
        textColor=colors.HexColor('#1A365D'),
        spaceAfter=4
    )
    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=11,
        leading=15,
        textColor=colors.HexColor('#4A5568'),
        spaceAfter=12
    )
    h2_style = ParagraphStyle(
        'Heading2_Custom',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=17,
        textColor=colors.HexColor('#2B6CB0'),
        spaceBefore=12,
        spaceAfter=4
    )
    code_desc_style = ParagraphStyle(
        'CodeDesc',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=9,
        leading=13,
        textColor=colors.HexColor('#4A5568'),
        spaceAfter=8
    )
    code_style = ParagraphStyle(
        'CodeStyle',
        parent=styles['Code'],
        fontName='Courier',
        fontSize=7,
        leading=9.5,
        textColor=colors.HexColor('#1A202C')
    )

    story = []

    # Title & Metadata
    story.append(Paragraph("COMPLETE SOURCE CODE & SQL IMPLEMENTATION", title_style))
    story.append(Paragraph("Market Basket Analysis Using Python, Oracle SQL & Power BI | HCL Tech Submission", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#2B6CB0'), spaceAfter=14))

    files_to_include = [
        ("1. Python Data Cleansing & Extraction Pipeline", "src/data_cleaning.py", 
         "Implements duplicate row filtering, ProductID name imputation, guest user handling, return exclusion, and Star Schema extraction."),
        
        ("2. Python Apriori Association Rule Mining Engine", "src/association_mining.py",
         "Constructs one-hot encoded transaction matrices, generates frequent itemsets via Apriori, and calculates Support, Confidence, and Lift."),
        
        ("3. Python vs. Oracle SQL Mathematical Parity Engine", "src/validate_parity.py",
         "Executes exact SQL self-join emulation against Python item pairs, verifying 100% mathematical parity across all 253 pairs."),
        
        ("4. Oracle SQL Script 01: Relational Schema & Indexes", "sql/01_create_tables.sql",
         "Oracle DDL creating Staging, Dimension tables (DimProduct, DimCustomer, DimDate), and indexed FactTransactions table."),
        
        ("5. Oracle SQL Script 03: Data Cleaning & Star Schema Population", "sql/03_data_cleaning.sql",
         "Transforms staging data, performs name imputation, maps guest accounts, and populates the analytical Star Schema."),
        
        ("6. Oracle SQL Script 04: Product-Pair Self-Joins", "sql/04_item_pair_analysis.sql",
         "SQL Self-Join query with canonical inequality (f1.ProductID < f2.ProductID) to avoid duplicate and reversed pairs."),
        
        ("7. Oracle SQL Script 05: Pure SQL Association Metrics (CTEs)", "sql/05_association_metrics.sql",
         "Calculates Support, Confidence, and Lift directly in Oracle SQL using analytical CTEs and window joins."),
        
        ("8. Oracle SQL Script 06: Power BI Optimized Views", "sql/06_create_views.sql",
         "Production views for Power BI Direct Query: executive KPIs, top-selling products, affinity heatmap, and data quality audits."),
        
        ("9. Python Synthetic Retail Dataset Generator", "src/generate_dataset.py",
         "Generates 8,189 realistic POS transaction lines across 2,500 baskets with injected quality flaws (returns, duplicates, guest checkouts).")
    ]

    for section_title, rel_path, desc in files_to_include:
        full_path = os.path.join(base_dir, rel_path)
        if os.path.exists(full_path):
            with open(full_path, "r", encoding="utf-8") as f:
                code_content = f.read()

            story.append(Paragraph(section_title, h2_style))
            story.append(Paragraph(f"File Path: <b>{rel_path}</b> — {desc}", code_desc_style))
            story.append(Preformatted(code_content, code_style))
            story.append(Spacer(1, 12))
            story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor('#CBD5E0'), spaceAfter=12))

    doc.build(story)
    print(f"Generated Source Code PDF at: {output_pdf_path}")

if __name__ == "__main__":
    b_dir = r"C:\Users\kumar\OneDrive\Desktop\class\project\hcl\Market-Basket-Analysis"
    out_pdf = os.path.join(b_dir, "reports", "Market_Basket_Analysis_Code.pdf")
    generate_code_pdf(b_dir, out_pdf)
