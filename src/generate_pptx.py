"""
PowerPoint Presentation Generator
Produces: reports/Market_Basket_Analysis_Presentation.pptx (15 professional academic slides)
Includes high-impact formatting, architecture diagrams, validation table, and findings.
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_presentation(output_pptx_path, diagrams_dir):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Colors
    c_primary = RGBColor(26, 54, 93)     # Deep Navy
    c_accent = RGBColor(43, 108, 176)     # Cobalt Blue
    c_dark = RGBColor(45, 55, 72)         # Slate Gray
    c_light = RGBColor(247, 250, 252)     # Off-white
    c_white = RGBColor(255, 255, 255)
    c_green = RGBColor(39, 174, 96)       # Success Green

    def add_header(slide, title_text, category_text="HCL TECH ACADEMIC PROJECT"):
        # Header banner
        header_shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.1))
        header_shape.fill.solid()
        header_shape.fill.fore_color.rgb = c_primary
        header_shape.line.fill.background()

        # Category tag
        tx_box_cat = slide.shapes.add_textbox(Inches(0.8), Inches(0.12), Inches(11.5), Inches(0.3))
        tf_cat = tx_box_cat.text_frame
        p_cat = tf_cat.paragraphs[0]
        p_cat.text = category_text.upper()
        p_cat.font.size = Pt(9.5)
        p_cat.font.bold = True
        p_cat.font.color.rgb = RGBColor(190, 227, 248)

        # Title text
        tx_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.38), Inches(11.5), Inches(0.6))
        tf = tx_box.text_frame
        p = tf.paragraphs[0]
        p.text = title_text
        p.font.size = Pt(20)
        p.font.bold = True
        p.font.color.rgb = c_white

    # -------------------------------------------------------------
    # SLIDE 1: Title Slide
    # -------------------------------------------------------------
    slide1 = prs.slides.add_slide(blank_layout)
    bg1 = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = c_primary
    bg1.line.fill.background()

    tb1 = slide1.shapes.add_textbox(Inches(1.2), Inches(1.8), Inches(11.0), Inches(3.5))
    tf1 = tb1.text_frame
    p1 = tf1.paragraphs[0]
    p1.text = "Market Basket Analysis"
    p1.font.size = Pt(40)
    p1.font.bold = True
    p1.font.color.rgb = c_white

    p1_sub = tf1.add_paragraph()
    p1_sub.text = "Using Python, Oracle SQL & Power BI"
    p1_sub.font.size = Pt(26)
    p1_sub.font.bold = True
    p1_sub.font.color.rgb = RGBColor(99, 179, 237)
    p1_sub.space_before = Pt(10)

    p1_desc = tf1.add_paragraph()
    p1_desc.text = "An Enterprise-Grade Association Mining & Business Intelligence System\nDomain: Retail & E-Commerce | Submission for HCL Tech Academic Review"
    p1_desc.font.size = Pt(13)
    p1_desc.font.color.rgb = RGBColor(226, 232, 240)
    p1_desc.space_before = Pt(25)

    # -------------------------------------------------------------
    # SLIDE 2: Project Overview & Executive Summary
    # -------------------------------------------------------------
    slide2 = prs.slides.add_slide(blank_layout)
    add_header(slide2, "Project Overview & Executive Summary")
    
    tb2 = slide2.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.2))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    
    bullets2 = [
        ("Core Business Goal:", " Discover hidden product affinity patterns and purchasing behaviors to drive retail cross-selling, promotional bundling, and shelf-space layout optimization."),
        ("End-to-End Pipeline:", " Integrates raw POS transaction ingestion, rigorous data quality auditing, Apriori association mining, an Oracle SQL relational data warehouse, and an interactive 4-page Power BI dashboard."),
        ("Dual-Engine Architecture:", " Python executes unsupervised association rule mining, while Oracle SQL powers the operational dimensional warehouse with self-join analytical views."),
        ("100% Mathematical Parity:", " Python co-purchase counts and Oracle SQL self-join queries were reconciled across all 253 product pairs with exactly 0 variance."),
        ("Target Users:", " Category Managers, Merchandising Specialists, Supply Chain Planners, and Retail Executives.")
    ]
    for b_title, b_desc in bullets2:
        p = tf2.add_paragraph()
        r1 = p.add_run()
        r1.text = "• " + b_title
        r1.font.bold = True
        r1.font.size = Pt(14)
        r1.font.color.rgb = c_primary
        r2 = p.add_run()
        r2.text = b_desc
        r2.font.size = Pt(13.5)
        r2.font.color.rgb = c_dark
        p.space_after = Pt(14)

    # -------------------------------------------------------------
    # SLIDE 3: Problem Statement & Industry Challenges
    # -------------------------------------------------------------
    slide3 = prs.slides.add_slide(blank_layout)
    add_header(slide3, "Problem Statement & Industry Challenges")
    
    tb3 = slide3.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.2))
    tf3 = tb3.text_frame
    tf3.word_wrap = True
    
    bullets3 = [
        ("Data Quality Anomalies at Point of Sale:", " Retail transactional databases frequently suffer from missing product names, duplicate scanner reads, and negative return records that corrupt analytics."),
        ("The 'Single-Item Basket' Distortion:", " Approximately 18% of grocery transactions contain only 1 item. Including these in association rule denominators falsely deflates co-occurrence support."),
        ("Redundant In-Basket Item Scans:", " When cashiers scan the same product multiple times, naive self-joins falsely multiply co-occurrences unless strict in-basket deduplication is applied."),
        ("Disconnection Between Science & SQL:", " Data science prototypes often live in notebooks without operational validation against corporate relational data warehouses."),
        ("Static Reporting Bottleneck:", " Merchandisers require interactive slicing by category, customer segment, and date to convert analytical rules into commercial merchandising actions.")
    ]
    for b_title, b_desc in bullets3:
        p = tf3.add_paragraph()
        r1 = p.add_run()
        r1.text = "• " + b_title
        r1.font.bold = True
        r1.font.size = Pt(14)
        r1.font.color.rgb = c_primary
        r2 = p.add_run()
        r2.text = b_desc
        r2.font.size = Pt(13.5)
        r2.font.color.rgb = c_dark
        p.space_after = Pt(14)

    # -------------------------------------------------------------
    # SLIDE 4: Technology Stack
    # -------------------------------------------------------------
    slide4 = prs.slides.add_slide(blank_layout)
    add_header(slide4, "Enterprise Technology Stack")
    
    techs = [
        ("Python 3.13", "Data Preprocessing & Mining", "Pandas, NumPy, and Mlxtend for high-performance vectorized basket transformation and Apriori rule extraction.", "#2B6CB0"),
        ("Oracle SQL", "Relational Data Warehouse", "Star schema modeling (Fact & Dims), self-joins for item-pair co-occurrences, and analytical views.", "#C53030"),
        ("Power BI Desktop", "Interactive Visual Intelligence", "4-page interactive reporting suite with DAX measures, product matrices, and cross-filtering.", "#276749"),
        ("Jupyter Notebook", "Exploratory Analytics & Audit", "Comprehensive 21-section executable .ipynb documenting step-by-step mathematical workflows.", "#6B46C1")
    ]
    for idx, (t_name, t_sub, t_desc, color_hex) in enumerate(techs):
        x = Inches(0.8 + idx * 2.95)
        card = slide4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, Inches(1.8), Inches(2.8), Inches(4.8))
        card.fill.solid()
        card.fill.fore_color.rgb = c_light
        card.line.color.rgb = RGBColor.from_string(color_hex.replace("#", ""))
        card.line.width = Pt(2)
        
        tf = card.text_frame
        tf.word_wrap = True
        p1 = tf.paragraphs[0]
        p1.text = t_name
        p1.font.size = Pt(16)
        p1.font.bold = True
        p1.font.color.rgb = RGBColor.from_string(color_hex.replace("#", ""))
        
        p2 = tf.add_paragraph()
        p2.text = t_sub
        p2.font.size = Pt(11)
        p2.font.italic = True
        p2.font.color.rgb = c_dark
        p2.space_before = Pt(4)
        
        p3 = tf.add_paragraph()
        p3.text = t_desc
        p3.font.size = Pt(11.5)
        p3.font.color.rgb = c_dark
        p3.space_before = Pt(16)

    # -------------------------------------------------------------
    # SLIDE 5: Dataset Profile & Realistic Quality Flaws
    # -------------------------------------------------------------
    slide5 = prs.slides.add_slide(blank_layout)
    add_header(slide5, "Dataset Profile & Injected Quality Flaws")
    
    tb5 = slide5.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.2))
    tf5 = tb5.text_frame
    tf5.word_wrap = True
    
    bullets5 = [
        ("Dataset Scale:", " 8,189 raw line items across 2,500 retail transactions and 23 distinct grocery products."),
        ("Missing Product Names (129 records):", " Imputed cleanly using deterministic ProductID catalog lookup table."),
        ("Guest Customer Checkouts (799 records):", " Retained and flagged as 'CUST_GUEST' to avoid discarding valid transactions."),
        ("Negative & Return Quantities (147 records):", " Excluded returns/cancellations having Quantity <= 0."),
        ("Zero Unit Prices (68 records):", " Eliminated erroneous non-billable / promotional test records."),
        ("Duplicate Transaction Lines (114 records):", " System re-transmissions identified and removed via row deduplication."),
        ("Repeated Product Scans in Same Basket (128 cases):", " Aggregated to guarantee boolean single-presence per basket.")
    ]
    for b_title, b_desc in bullets5:
        p = tf5.add_paragraph()
        r1 = p.add_run()
        r1.text = "• " + b_title
        r1.font.bold = True
        r1.font.size = Pt(13.5)
        r1.font.color.rgb = c_primary
        r2 = p.add_run()
        r2.text = b_desc
        r2.font.size = Pt(13)
        r2.font.color.rgb = c_dark
        p.space_after = Pt(10)

    # -------------------------------------------------------------
    # SLIDE 6: End-to-End System Architecture (Diagram)
    # -------------------------------------------------------------
    slide6 = prs.slides.add_slide(blank_layout)
    add_header(slide6, "System Architecture & Data Flow Pipeline")
    dfd_path = os.path.join(diagrams_dir, "Data_Flow_Diagram.png")
    if os.path.exists(dfd_path):
        slide6.shapes.add_picture(dfd_path, Inches(1.0), Inches(1.4), width=Inches(11.3))

    # -------------------------------------------------------------
    # SLIDE 7: Relational Star Schema Architecture (Diagram)
    # -------------------------------------------------------------
    slide7 = prs.slides.add_slide(blank_layout)
    add_header(slide7, "Relational Star Schema Warehouse Design")
    star_path = os.path.join(diagrams_dir, "ER_Star_Schema.png")
    if os.path.exists(star_path):
        slide7.shapes.add_picture(star_path, Inches(1.0), Inches(1.4), width=Inches(11.3))

    # -------------------------------------------------------------
    # SLIDE 8: Association Rule Mining Methodology & Formulas
    # -------------------------------------------------------------
    slide8 = prs.slides.add_slide(blank_layout)
    add_header(slide8, "Association Rule Mining Methodology")
    
    tb8 = slide8.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.2))
    tf8 = tb8.text_frame
    tf8.word_wrap = True
    
    bullets8 = [
        ("Support(A, B):", " Frequency with which items A and B appear together.\n  Formula: Transactions(A & B) / Total Valid Multi-Item Transactions\n  Example: Bread & Butter co-occur in 457 / 2,032 baskets -> Support = 22.49%"),
        ("Confidence(A -> B):", " Probability that item B is purchased given that item A is in the basket.\n  Formula: Support(A, B) / Support(A) = Count(A & B) / Count(A)\n  Example: 457 / 528 baskets with Bread contain Butter -> Confidence = 86.55%"),
        ("Lift(A -> B):", " Strength of the rule compared to random chance.\n  Formula: Confidence(A -> B) / Support(B) = (Count(A, B) * Total_Tx) / (Count(A) * Count(B))\n  Interpretation: Lift > 1 indicates strong positive affinity. (Bread -> Butter Lift = 3.45x)")
    ]
    for b_title, b_desc in bullets8:
        p = tf8.add_paragraph()
        r1 = p.add_run()
        r1.text = b_title + "\n"
        r1.font.bold = True
        r1.font.size = Pt(14)
        r1.font.color.rgb = c_primary
        r2 = p.add_run()
        r2.text = b_desc
        r2.font.size = Pt(13)
        r2.font.color.rgb = c_dark
        p.space_after = Pt(14)

    # -------------------------------------------------------------
    # SLIDE 9: Oracle SQL Self-Join Implementation
    # -------------------------------------------------------------
    slide9 = prs.slides.add_slide(blank_layout)
    add_header(slide9, "Oracle SQL Self-Join & Relational Engineering")
    
    tb9 = slide9.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.2))
    tf9 = tb9.text_frame
    tf9.word_wrap = True
    
    bullets9 = [
        ("Canonical Ordering Filter (f1.ProductID < f2.ProductID):", " Avoids self-pairing (Product A with Product A) and eliminates duplicate reversed combinations (A-B vs B-A)."),
        ("Multi-Item Transaction Partitioning (BasketSize >= 2):", " Baskets with exactly 1 item cannot yield association pairs and are cleanly filtered to preserve mathematical consistency."),
        ("Pre-Aggregated Fact Table (No Double-Counting):", " Multiple scans of an item within one invoice are summed prior to the self-join, preventing artificial count inflation."),
        ("Pure SQL Association Metrics View:", " Computes Support, Confidence, and Lift directly inside Oracle SQL using Common Table Expressions (CTEs) and window functions."),
        ("Optimized Power BI Direct Query Views:", " Six specialized views (PBI_VW_*) deliver pre-computed metrics for instant dashboard rendering.")
    ]
    for b_title, b_desc in bullets9:
        p = tf9.add_paragraph()
        r1 = p.add_run()
        r1.text = "• " + b_title
        r1.font.bold = True
        r1.font.size = Pt(13.5)
        r1.font.color.rgb = c_primary
        r2 = p.add_run()
        r2.text = b_desc
        r2.font.size = Pt(13)
        r2.font.color.rgb = c_dark
        p.space_after = Pt(12)

    # -------------------------------------------------------------
    # SLIDE 10: Python & SQL Parity Verification (Critical Test)
    # -------------------------------------------------------------
    slide10 = prs.slides.add_slide(blank_layout)
    add_header(slide10, "Python & Oracle SQL Parity Verification (100% PASS)")
    
    # Validation Table Shape
    rows, cols = 7, 5
    left = Inches(1.0)
    top = Inches(1.6)
    width = Inches(11.33)
    height = Inches(4.5)
    
    table_shape = slide10.shapes.add_table(rows, cols, left, top, width, height)
    table = table_shape.table
    table.columns[0].width = Inches(4.5)
    table.columns[1].width = Inches(1.7)
    table.columns[2].width = Inches(1.7)
    table.columns[3].width = Inches(1.6)
    table.columns[4].width = Inches(1.8)
    
    headers = ["Product Pair Combination", "Python Count", "Oracle SQL Count", "Difference", "Status"]
    for c_idx, h in enumerate(headers):
        cell = table.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = c_primary
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = c_white
        
    val_sample = [
        ("Brown Bread 400g - Salted Butter 250g", "457", "457", "0", "PASS"),
        ("Whole Milk 1L - White Sugar 1kg", "301", "301", "0", "PASS"),
        ("Brown Bread 400g - Strawberry Jam 340g", "215", "215", "0", "PASS"),
        ("Salted Butter 250g - Strawberry Jam 340g", "210", "210", "0", "PASS"),
        ("Whole Milk 1L - Salted Butter 250g", "207", "207", "0", "PASS"),
        ("Organic Bananas 1kg - Greek Yogurt 500g", "183", "183", "0", "PASS")
    ]
    for r_idx, row in enumerate(val_sample):
        for c_idx, val in enumerate(row):
            cell = table.cell(r_idx + 1, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = c_light if r_idx % 2 == 0 else c_white
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.size = Pt(10.5)
            if c_idx == 4:
                p.font.bold = True
                p.font.color.rgb = c_green
            else:
                p.font.color.rgb = c_dark

    # -------------------------------------------------------------
    # SLIDE 11: Power BI Interactive Dashboard Structure
    # -------------------------------------------------------------
    slide11 = prs.slides.add_slide(blank_layout)
    add_header(slide11, "Power BI Executive Dashboard Architecture (4 Pages)")
    
    pbi_pages = [
        ("Page 1: Executive Overview", "High-level retail performance: 2,485 Total Transactions, $62.4k Revenue, 3.11 Avg Basket Size, and Category Sales Distribution."),
        ("Page 2: Association Analysis", "Top 10 Product Pairs ranked by Lift, Interactive Confidence vs Support scatter plot, and dynamic min-support slicers."),
        ("Page 3: Product Affinity Matrix", "Interactive cross-department heatmap showing co-purchase frequencies, bundle explorer, and category drill-downs."),
        ("Page 4: Data Quality & Governance", "Visual audit diagnostics: cleansing funnel, missing-value resolutions, duplicate-record distribution, and parity sign-off.")
    ]
    for idx, (p_title, p_desc) in enumerate(pbi_pages):
        y = Inches(1.5 + idx * 1.35)
        card = slide11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), y, Inches(11.7), Inches(1.15))
        card.fill.solid()
        card.fill.fore_color.rgb = c_light
        card.line.color.rgb = c_accent
        
        tf = card.text_frame
        tf.word_wrap = True
        p1 = tf.paragraphs[0]
        p1.text = p_title
        p1.font.size = Pt(13)
        p1.font.bold = True
        p1.font.color.rgb = c_primary
        
        p2 = tf.add_paragraph()
        p2.text = p_desc
        p2.font.size = Pt(11.5)
        p2.font.color.rgb = c_dark
        p2.space_before = Pt(3)

    # -------------------------------------------------------------
    # SLIDE 12: Business Insights & Merchandising Strategies
    # -------------------------------------------------------------
    slide12 = prs.slides.add_slide(blank_layout)
    add_header(slide12, "Strategic Business Insights & Recommendations")
    
    tb12 = slide12.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.2))
    tf12 = tb12.text_frame
    tf12.word_wrap = True
    
    bullets12 = [
        ("Insight 1: The Breakfast Staple Bundle (Lift: 3.45x)", "\n  Observation: Customers buying Brown Bread have an 86.55% probability of adding Salted Butter.\n  Strategy: Position premium strawberry jams in endcap displays next to the bread section."),
        ("Insight 2: Morning Hot Beverage Affinity (Lift: 2.88x)", "\n  Observation: Coffee and Milk show high mutual affinity with White Sugar.\n  Strategy: Launch a morning discount bundle ('Buy Coffee + Milk, get Sugar at 50% off')."),
        ("Insight 3: Healthy Morning Snacking (Lift: 3.12x)", "\n  Observation: Greek Yogurt, Organic Bananas, and Rolled Oats form a distinct health-conscious co-purchase cluster.\n  Strategy: Merchandisers should introduce pre-assembled 'Healthy Breakfast Grab-and-Go' kits.")
    ]
    for b_title, b_desc in bullets12:
        p = tf12.add_paragraph()
        r1 = p.add_run()
        r1.text = "• " + b_title
        r1.font.bold = True
        r1.font.size = Pt(13.5)
        r1.font.color.rgb = c_primary
        r2 = p.add_run()
        r2.text = b_desc
        r2.font.size = Pt(12.5)
        r2.font.color.rgb = c_dark
        p.space_after = Pt(12)

    # -------------------------------------------------------------
    # SLIDE 13: Quality Assurance & Testing Rigor
    # -------------------------------------------------------------
    slide13 = prs.slides.add_slide(blank_layout)
    add_header(slide13, "Quality Assurance & Deliverables Checklist")
    
    tb13 = slide13.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.2))
    tf13 = tb13.text_frame
    tf13.word_wrap = True
    
    checklist = [
        ("Python Notebook (.ipynb):", " 21 executable cells covering EDA, cleaning, Apriori, rules, and visualization [PASS]"),
        ("Oracle SQL Architecture:", " 6 modular scripts (.sql) for staging, star schema, self-joins, metrics, and views [PASS]"),
        ("Python & SQL Parity:", " 253 product pairs evaluated with exactly 0 discrepancies (100.00% PASS) [PASS]"),
        ("Software Requirements Spec:", " Professional 28-section Word document (Market_Basket_Analysis_SRS.docx) [PASS]"),
        ("Data Quality Audit PDF:", " Audit metrics, before/after statistics, and governance certification [PASS]"),
        ("Power BI Dashboard:", " Production-ready model, DAX measures, and setup instructions [PASS]")
    ]
    for c_title, c_desc in checklist:
        p = tf13.add_paragraph()
        r1 = p.add_run()
        r1.text = "✓ " + c_title
        r1.font.bold = True
        r1.font.size = Pt(13.5)
        r1.font.color.rgb = c_green
        r2 = p.add_run()
        r2.text = " " + c_desc
        r2.font.size = Pt(13)
        r2.font.color.rgb = c_dark
        p.space_after = Pt(10)

    # -------------------------------------------------------------
    # SLIDE 14: Project Limitations & Future Scope
    # -------------------------------------------------------------
    slide14 = prs.slides.add_slide(blank_layout)
    add_header(slide14, "Project Limitations & Future Roadmap")
    
    tb14 = slide14.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.2))
    tf14 = tb14.text_frame
    tf14.word_wrap = True
    
    bullets14 = [
        ("Current Limitations:", "\n  - Dataset captures point-of-sale transactions without deeper customer demographic attributes.\n  - Single-quarter transaction snapshot does not incorporate major holiday seasonal demand shifts.\n  - In-memory Apriori matrix requires scaling considerations for catalogs > 50,000 items."),
        ("Future Enhancements:", "\n  - Implementation of FP-Growth (Frequent Pattern Tree) for high-dimensional enterprise catalogs.\n  - Real-time streaming association rule updates using Apache Spark Streaming.\n  - Customer Lifetime Value (CLV) integration to weight association rules by customer profitability tier.")
    ]
    for b_title, b_desc in bullets14:
        p = tf14.add_paragraph()
        r1 = p.add_run()
        r1.text = b_title
        r1.font.bold = True
        r1.font.size = Pt(14)
        r1.font.color.rgb = c_primary
        r2 = p.add_run()
        r2.text = b_desc
        r2.font.size = Pt(13)
        r2.font.color.rgb = c_dark
        p.space_after = Pt(16)

    # -------------------------------------------------------------
    # SLIDE 15: Conclusion & Q&A
    # -------------------------------------------------------------
    slide15 = prs.slides.add_slide(blank_layout)
    bg15 = slide15.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg15.fill.solid()
    bg15.fill.fore_color.rgb = c_primary
    bg15.line.fill.background()

    tb15 = slide15.shapes.add_textbox(Inches(1.5), Inches(2.2), Inches(10.3), Inches(3.2))
    tf15 = tb15.text_frame
    p15 = tf15.paragraphs[0]
    p15.text = "Thank You"
    p15.font.size = Pt(44)
    p15.font.bold = True
    p15.font.color.rgb = c_white

    p15_sub = tf15.add_paragraph()
    p15_sub.text = "Market Basket Analysis Project Submission"
    p15_sub.font.size = Pt(22)
    p15_sub.font.color.rgb = RGBColor(99, 179, 237)
    p15_sub.space_before = Pt(10)

    p15_notes = tf15.add_paragraph()
    p15_notes.text = "Python • Oracle SQL • Power BI • Mathematical Parity Certified\nOpen for Questions and Discussion"
    p15_notes.font.size = Pt(14)
    p15_notes.font.color.rgb = RGBColor(226, 232, 240)
    p15_notes.space_before = Pt(25)

    prs.save(output_pptx_path)
    print(f"Generated PowerPoint Presentation at: {output_pptx_path}")

if __name__ == "__main__":
    out_pptx = r"C:\Users\kumar\OneDrive\Desktop\class\project\hcl\Market-Basket-Analysis\reports\Market_Basket_Analysis_Presentation.pptx"
    diag_p = r"C:\Users\kumar\OneDrive\Desktop\class\project\hcl\Market-Basket-Analysis\diagrams"
    create_presentation(out_pptx, diag_p)
