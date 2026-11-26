"""
PowerPoint Presentation PDF Generator
Produces a high-resolution, landscape presentation slide deck in PDF format:
reports/Market_Basket_Analysis_Presentation.pdf
Matches all 15 slides with exact visuals, colors, diagrams, tables, and typography.
"""

import os
from reportlab.lib.pagesizes import landscape, letter
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

def generate_presentation_pdf(output_pdf_path, diagrams_dir):
    os.makedirs(os.path.dirname(output_pdf_path), exist_ok=True)
    
    # 11 x 8.5 inches landscape (792 x 612 pt)
    page_w, page_h = 792, 612
    doc = SimpleDocTemplate(
        output_pdf_path,
        pagesize=(page_w, page_h),
        leftMargin=36, rightMargin=36,
        topMargin=30, bottomMargin=30
    )

    styles = getSampleStyleSheet()

    # Slide Styles
    title_slide_title = ParagraphStyle(
        'TitleSlideTitle',
        fontName='Helvetica-Bold',
        fontSize=32,
        leading=38,
        textColor=colors.white,
        spaceAfter=10
    )
    title_slide_sub = ParagraphStyle(
        'TitleSlideSub',
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=26,
        textColor=colors.HexColor('#63B3ED'),
        spaceAfter=20
    )
    title_slide_meta = ParagraphStyle(
        'TitleSlideMeta',
        fontName='Helvetica',
        fontSize=12,
        leading=18,
        textColor=colors.HexColor('#E2E8F0')
    )

    slide_header_tag = ParagraphStyle(
        'SlideHeaderTag',
        fontName='Helvetica-Bold',
        fontSize=8.5,
        leading=11,
        textColor=colors.HexColor('#2B6CB0')
    )
    slide_title = ParagraphStyle(
        'SlideTitle',
        fontName='Helvetica-Bold',
        fontSize=18,
        leading=22,
        textColor=colors.HexColor('#1A365D'),
        spaceAfter=12
    )

    bullet_title = ParagraphStyle(
        'BulletTitle',
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=15,
        textColor=colors.HexColor('#1A365D')
    )
    bullet_body = ParagraphStyle(
        'BulletBody',
        fontName='Helvetica',
        fontSize=10.5,
        leading=14.5,
        textColor=colors.HexColor('#2D3748')
    )

    th_style = ParagraphStyle(
        'THStyle',
        fontName='Helvetica-Bold',
        fontSize=9.5,
        leading=12,
        textColor=colors.white
    )
    td_style = ParagraphStyle(
        'TDStyle',
        fontName='Helvetica',
        fontSize=9,
        leading=12,
        textColor=colors.HexColor('#2D3748')
    )
    td_pass = ParagraphStyle(
        'TDPass',
        fontName='Helvetica-Bold',
        fontSize=9.5,
        leading=12,
        textColor=colors.HexColor('#276749')
    )

    story = []

    def add_slide_header(title_text):
        story.append(Paragraph("HCL TECH ACADEMIC PROJECT SUBMISSION", slide_header_tag))
        story.append(Paragraph(title_text, slide_title))
        header_table = Table([[""]], colWidths=[720], rowHeights=[2])
        header_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#2B6CB0')),
            ('BOTTOMPADDING', (0,0), (-1,-1), 0),
            ('TOPPADDING', (0,0), (-1,-1), 0),
        ]))
        story.append(header_table)
        story.append(Spacer(1, 14))

    # ---------------------------------------------------------
    # Slide 1: Title Slide (Dark Blue Hero)
    # ---------------------------------------------------------
    hero_content = [
        [Paragraph("Market Basket Analysis", title_slide_title)],
        [Paragraph("Using Python, Oracle SQL & Power BI", title_slide_sub)],
        [Paragraph("An Enterprise-Grade Association Rule Mining & Business Intelligence System<br/>"
                   "Domain: Retail & E-Commerce | Submission for HCL Tech Academic Review<br/>"
                   "Technology: Python 3.13 • Oracle SQL • Power BI Desktop • 100% Parity Certified", title_slide_meta)]
    ]
    hero_table = Table(hero_content, colWidths=[720], rowHeights=[120, 70, 160])
    hero_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#1A365D')),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LEFTPADDING', (0, 0), (-1, -1), 40),
        ('RIGHTPADDING', (0, 0), (-1, -1), 40),
    ]))
    story.append(hero_table)
    story.append(PageBreak())

    # ---------------------------------------------------------
    # Slide 2: Project Overview & Executive Summary
    # ---------------------------------------------------------
    add_slide_header("Slide 2: Project Overview & Executive Summary")
    bullets2 = [
        ("• Core Business Goal: ", "Discover hidden product affinity patterns and purchasing behaviors to drive retail cross-selling, promotional bundling, and shelf-space layout optimization."),
        ("• End-to-End Pipeline: ", "Integrates raw POS transaction ingestion, rigorous data quality auditing, Apriori association mining, an Oracle SQL relational data warehouse, and an interactive 4-page Power BI dashboard."),
        ("• Dual-Engine Architecture: ", "Python executes unsupervised association rule mining, while Oracle SQL powers the operational dimensional warehouse with self-join analytical views."),
        ("• 100% Mathematical Parity: ", "Python co-purchase counts and Oracle SQL self-join queries were reconciled across all 253 product pairs with exactly 0 variance."),
        ("• Target Users: ", "Category Managers, Merchandising Specialists, Supply Chain Planners, and Retail Executives.")
    ]
    for b_title, b_desc in bullets2:
        story.append(Paragraph(f"<b>{b_title}</b>{b_desc}", bullet_body))
        story.append(Spacer(1, 10))
    story.append(PageBreak())

    # ---------------------------------------------------------
    # Slide 3: Problem Statement & Industry Challenges
    # ---------------------------------------------------------
    add_slide_header("Slide 3: Problem Statement & Industry Challenges")
    bullets3 = [
        ("• Data Quality Anomalies at POS: ", "Retail databases frequently suffer from missing product names, duplicate scanner reads, and negative return records that corrupt downstream analytics."),
        ("• The 'Single-Item Basket' Distortion: ", "Approximately 18.23% of grocery transactions contain only 1 item. Including these in association rule denominators falsely deflates co-occurrence support."),
        ("• Redundant In-Basket Item Scans: ", "When cashiers scan the same product multiple times, naive self-joins falsely multiply co-occurrences unless strict in-basket deduplication is applied."),
        ("• Disconnection Between Science & SQL: ", "Data science prototypes often live in notebooks without operational validation against corporate relational data warehouses."),
        ("• Static Reporting Bottleneck: ", "Merchandisers require interactive slicing by category, customer segment, and date to convert analytical rules into commercial merchandising actions.")
    ]
    for b_title, b_desc in bullets3:
        story.append(Paragraph(f"<b>{b_title}</b>{b_desc}", bullet_body))
        story.append(Spacer(1, 10))
    story.append(PageBreak())

    # ---------------------------------------------------------
    # Slide 4: Enterprise Technology Stack
    # ---------------------------------------------------------
    add_slide_header("Slide 4: Enterprise Technology Stack")
    tech_data = [
        [Paragraph("Technology", th_style), Paragraph("Component Role", th_style), Paragraph("Key Capabilities & Tools", th_style)],
        [Paragraph("<b>Python 3.13</b>", td_style), Paragraph("Data Preprocessing & Mining", td_style), Paragraph("Pandas, NumPy, and Mlxtend for high-performance vectorized basket transformation and Apriori rule extraction.", td_style)],
        [Paragraph("<b>Oracle SQL</b>", td_style), Paragraph("Relational Data Warehouse", td_style), Paragraph("Star schema modeling (Fact & Dims), self-joins for item-pair co-occurrences, and analytical views.", td_style)],
        [Paragraph("<b>Power BI Desktop</b>", td_style), Paragraph("Interactive Visual Intelligence", td_style), Paragraph("4-page interactive reporting suite with DAX measures, product matrices, and cross-filtering.", td_style)],
        [Paragraph("<b>Jupyter Notebook</b>", td_style), Paragraph("Exploratory Analytics & Audit", td_style), Paragraph("Comprehensive 21-section executable .ipynb documenting step-by-step mathematical workflows.", td_style)]
    ]
    t_tech = Table(tech_data, colWidths=[120, 180, 420])
    t_tech.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1A365D')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E0')),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#F7FAFC')]),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(t_tech)
    story.append(PageBreak())

    # ---------------------------------------------------------
    # Slide 5: Dataset Profile & Injected Quality Flaws
    # ---------------------------------------------------------
    add_slide_header("Slide 5: Dataset Profile & Quality Governance")
    bullets5 = [
        ("• Ingested Scale: ", "8,189 raw line items across 2,500 retail transactions and 23 distinct grocery products."),
        ("• Missing Product Names (129 records): ", "Imputed cleanly using deterministic ProductID catalog lookup table (0 unresolvable)."),
        ("• Guest Customer Checkouts (799 records): ", "Retained and flagged as 'CUST_GUEST' to avoid discarding valid transactions."),
        ("• Negative & Return Quantities (147 records): ", "Excluded returns/cancellations having Quantity <= 0."),
        ("• Zero Unit Prices (68 records): ", "Eliminated erroneous non-billable / promotional test records."),
        ("• Duplicate Transaction Lines (114 records): ", "System re-transmissions identified and removed via row deduplication."),
        ("• Repeated Product Scans in Same Basket (128 cases): ", "Aggregated to guarantee boolean single-presence per basket.")
    ]
    for b_title, b_desc in bullets5:
        story.append(Paragraph(f"<b>{b_title}</b>{b_desc}", bullet_body))
        story.append(Spacer(1, 8))
    story.append(PageBreak())

    # ---------------------------------------------------------
    # Slide 6: End-to-End System Architecture (Diagram)
    # ---------------------------------------------------------
    add_slide_header("Slide 6: System Architecture & Data Flow Pipeline")
    dfd_path = os.path.join(diagrams_dir, "Data_Flow_Diagram.png")
    if os.path.exists(dfd_path):
        story.append(Image(dfd_path, width=700, height=400))
    story.append(PageBreak())

    # ---------------------------------------------------------
    # Slide 7: Relational Star Schema Warehouse Design (Diagram)
    # ---------------------------------------------------------
    add_slide_header("Slide 7: Relational Star Schema Architecture")
    star_path = os.path.join(diagrams_dir, "ER_Star_Schema.png")
    if os.path.exists(star_path):
        story.append(Image(star_path, width=700, height=400))
    story.append(PageBreak())

    # ---------------------------------------------------------
    # Slide 8: Association Rule Mining Methodology & Formulas
    # ---------------------------------------------------------
    add_slide_header("Slide 8: Association Rule Mining Methodology")
    bullets8 = [
        ("1. Support(A, B): ", "Frequency with which items A and B appear together in transactions.<br/>"
                               "<b>Formula:</b> Count(A ∩ B) / Total Multi-Item Transactions<br/>"
                               "<b>Example:</b> Bread & Butter co-occur in 457 / 2,032 baskets -> <b>Support = 22.49%</b>"),
        ("2. Confidence(A -> B): ", "Probability that item B is purchased given that item A is in the basket.<br/>"
                                   "<b>Formula:</b> Count(A ∩ B) / Count(A)<br/>"
                                   "<b>Example:</b> 457 / 528 baskets with Bread contain Butter -> <b>Confidence = 86.55%</b>"),
        ("3. Lift(A -> B): ", "Strength of the association rule compared to random independence.<br/>"
                             "<b>Formula:</b> Confidence(A -> B) / Support(B) = (Count(A ∩ B) * N) / (Count(A) * Count(B))<br/>"
                             "<b>Interpretation:</b> Lift > 1 indicates positive affinity. (Bread -> Butter <b>Lift = 3.45x</b>)")
    ]
    for b_title, b_desc in bullets8:
        story.append(Paragraph(f"<b>{b_title}</b>{b_desc}", bullet_body))
        story.append(Spacer(1, 10))
    story.append(PageBreak())

    # ---------------------------------------------------------
    # Slide 9: Oracle SQL Self-Join Implementation
    # ---------------------------------------------------------
    add_slide_header("Slide 9: Oracle SQL Self-Join & Relational Engineering")
    bullets9 = [
        ("• Canonical Inequality Filter (f1.ProductID < f2.ProductID): ", "Avoids self-pairing (Product A with Product A) and eliminates duplicate reversed combinations (A-B vs B-A)."),
        ("• Multi-Item Transaction Partitioning (BasketSize >= 2): ", "Baskets with exactly 1 item cannot yield association pairs and are cleanly filtered to preserve mathematical consistency."),
        ("• Pre-Aggregated Fact Table (No Double-Counting): ", "Multiple scans of an item within one invoice are summed prior to the self-join, preventing artificial count inflation."),
        ("• Pure SQL Association Metrics View: ", "Computes Support, Confidence, and Lift directly inside Oracle SQL using Common Table Expressions (CTEs) and window functions."),
        ("• Production Power BI Views: ", "Six specialized views (PBI_VW_*) deliver pre-computed metrics for instant dashboard rendering.")
    ]
    for b_title, b_desc in bullets9:
        story.append(Paragraph(f"<b>{b_title}</b>{b_desc}", bullet_body))
        story.append(Spacer(1, 10))
    story.append(PageBreak())

    # ---------------------------------------------------------
    # Slide 10: Python & SQL Parity Verification (100% PASS)
    # ---------------------------------------------------------
    add_slide_header("Slide 10: Python vs. Oracle SQL Parity Verification (100% PASS)")
    val_data = [
        [Paragraph("Product Pair Combination", th_style), Paragraph("Python Count", th_style), Paragraph("Oracle SQL Count", th_style), Paragraph("Variance", th_style), Paragraph("Audit Status", th_style)],
        [Paragraph("Brown Bread 400g - Salted Butter 250g", td_style), Paragraph("457", td_style), Paragraph("457", td_style), Paragraph("0", td_style), Paragraph("PASS", td_pass)],
        [Paragraph("Whole Milk 1L - White Sugar 1kg", td_style), Paragraph("301", td_style), Paragraph("301", td_style), Paragraph("0", td_style), Paragraph("PASS", td_pass)],
        [Paragraph("Brown Bread 400g - Strawberry Jam 340g", td_style), Paragraph("215", td_style), Paragraph("215", td_style), Paragraph("0", td_style), Paragraph("PASS", td_pass)],
        [Paragraph("Salted Butter 250g - Strawberry Jam 340g", td_style), Paragraph("210", td_style), Paragraph("210", td_style), Paragraph("0", td_style), Paragraph("PASS", td_pass)],
        [Paragraph("Whole Milk 1L - Salted Butter 250g", td_style), Paragraph("207", td_style), Paragraph("207", td_style), Paragraph("0", td_style), Paragraph("PASS", td_pass)],
        [Paragraph("Whole Milk 1L - Brown Bread 400g", td_style), Paragraph("198", td_style), Paragraph("198", td_style), Paragraph("0", td_style), Paragraph("PASS", td_pass)],
        [Paragraph("Organic Bananas 1kg - Greek Yogurt 500g", td_style), Paragraph("183", td_style), Paragraph("183", td_style), Paragraph("0", td_style), Paragraph("PASS", td_pass)],
        [Paragraph("Potato Chips 150g - Sparkling Water 1.5L", td_style), Paragraph("181", td_style), Paragraph("181", td_style), Paragraph("0", td_style), Paragraph("PASS", td_pass)],
    ]
    t_val = Table(val_data, colWidths=[280, 100, 110, 80, 150])
    t_val.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1A365D')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E0')),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#F7FAFC')]),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_val)
    story.append(Spacer(1, 10))
    story.append(Paragraph("<b>Certification:</b> Reconciled all 253 canonical product pairs with 0 variance (100.00% Exact Parity).", bullet_body))
    story.append(PageBreak())

    # ---------------------------------------------------------
    # Slide 11: Power BI Interactive Dashboard Structure
    # ---------------------------------------------------------
    add_slide_header("Slide 11: Power BI Dashboard Architecture (4 Pages)")
    pbi_pages = [
        ("• Page 1: Executive Overview: ", "High-level retail performance: 2,485 Total Transactions, $62.4k Revenue, 3.11 Avg Basket Size, and Category Sales Distribution."),
        ("• Page 2: Association Analysis: ", "Top 10 Product Pairs ranked by Lift, Interactive Confidence vs Support scatter plot, and dynamic min-support slicers."),
        ("• Page 3: Product Affinity Matrix: ", "Interactive cross-department heatmap showing co-purchase frequencies, bundle explorer, and category drill-downs."),
        ("• Page 4: Data Quality & Governance: ", "Visual audit diagnostics: cleansing funnel, missing-value resolutions, duplicate-record distribution, and parity sign-off.")
    ]
    for b_title, b_desc in pbi_pages:
        story.append(Paragraph(f"<b>{b_title}</b>{b_desc}", bullet_body))
        story.append(Spacer(1, 10))
    story.append(PageBreak())

    # ---------------------------------------------------------
    # Slide 12: Business Insights & Merchandising Strategies
    # ---------------------------------------------------------
    add_slide_header("Slide 12: Business Insights & Strategic Bundles")
    insights = [
        ("1. The Breakfast Staple Bundle (Lift: 3.45x): ", "Brown Bread, Salted Butter, and Strawberry Jam show strong mutual affinity.<br/>"
                                                          "<b>Action:</b> Create bakery-adjacent jam endcaps and introduce breakfast combo discount coupons."),
        ("2. Morning Hot Beverage Affinity (Lift: 2.88x): ", "Arabica Coffee and Whole Milk show strong co-occurrence with White Sugar.<br/>"
                                                             "<b>Action:</b> Position specialty coffee beans and sweeteners next to refrigerated dairy displays."),
        ("3. Healthy Grab-and-Go Morning Cluster (Lift: 3.12x): ", "Greek Yogurt, Organic Bananas, and Rolled Oats exhibit mutual affinity.<br/>"
                                                                    "<b>Action:</b> Merchandise pre-packaged 'Healthy Breakfast Kits' in produce grab-and-go coolers.")
    ]
    for b_title, b_desc in insights:
        story.append(Paragraph(f"<b>{b_title}</b>{b_desc}", bullet_body))
        story.append(Spacer(1, 10))
    story.append(PageBreak())

    # ---------------------------------------------------------
    # Slide 13: Quality Assurance & Deliverables Checklist
    # ---------------------------------------------------------
    add_slide_header("Slide 13: Quality Assurance & Deliverables Checklist")
    qa_items = [
        ("✓ Python IPYNB Notebook: ", "21 executable sections covering EDA, cleaning, Apriori, rules, and visualization [PASS]"),
        ("✓ Oracle SQL Architecture: ", "6 modular scripts (.sql) for staging, star schema, self-joins, metrics, and views [PASS]"),
        ("✓ Python & SQL Parity: ", "253 product pairs evaluated with exactly 0 discrepancies (100.00% PASS) [PASS]"),
        ("✓ Software Requirements Spec: ", "Professional 28-section Word document (Market_Basket_Analysis_SRS.docx) [PASS]"),
        ("✓ Data Quality Audit PDF: ", "Audit metrics, before/after statistics, and governance certification [PASS]"),
        ("✓ Presentation Slide Deck: ", "Available in both .pptx and printable presentation PDF [PASS]")
    ]
    for b_title, b_desc in qa_items:
        story.append(Paragraph(f"<font color='#276749'><b>{b_title}</b></font>{b_desc}", bullet_body))
        story.append(Spacer(1, 8))
    story.append(PageBreak())

    # ---------------------------------------------------------
    # Slide 14: Project Limitations & Future Roadmap
    # ---------------------------------------------------------
    add_slide_header("Slide 14: Project Limitations & Future Roadmap")
    bullets14 = [
        ("• Current Limitations: ", "Dataset captures point-of-sale transactions without demographic customer data. Single-quarter window does not capture holiday seasonality. In-memory Apriori matrix requires scaling for catalogs > 50,000 SKUs."),
        ("• Future Enhancements: ", "Implement FP-Growth (Frequent Pattern Tree) for high-dimensional enterprise catalogs. Integrate Apache Kafka and Spark Streaming for real-time association updates. Incorporate Customer Lifetime Value (CLV) weighting.")
    ]
    for b_title, b_desc in bullets14:
        story.append(Paragraph(f"<b>{b_title}</b>{b_desc}", bullet_body))
        story.append(Spacer(1, 12))
    story.append(PageBreak())

    # ---------------------------------------------------------
    # Slide 15: Conclusion & Q&A
    # ---------------------------------------------------------
    hero15_content = [
        [Paragraph("Thank You", title_slide_title)],
        [Paragraph("Market Basket Analysis Project Submission", title_slide_sub)],
        [Paragraph("Python • Oracle SQL • Power BI • Mathematical Parity Certified<br/>"
                   "Domain: Retail & E-Commerce Data Analytics | HCL Tech Submission<br/>"
                   "Open for Evaluation & Questions", title_slide_meta)]
    ]
    hero15_table = Table(hero15_content, colWidths=[720], rowHeights=[120, 70, 160])
    hero15_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#1A365D')),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LEFTPADDING', (0, 0), (-1, -1), 40),
        ('RIGHTPADDING', (0, 0), (-1, -1), 40),
    ]))
    story.append(hero15_table)

    doc.build(story)
    print(f"Generated Presentation PDF at: {output_pdf_path}")

if __name__ == "__main__":
    out_pdf = r"C:\Users\kumar\OneDrive\Desktop\class\project\hcl\Market-Basket-Analysis\reports\Market_Basket_Analysis_Presentation.pdf"
    diag_p = r"C:\Users\kumar\OneDrive\Desktop\class\project\hcl\Market-Basket-Analysis\diagrams"
    generate_presentation_pdf(out_pdf, diag_p)
