"""
Architecture and Diagram Generator
Generates high-resolution PNG diagrams:
1. ER_Star_Schema.png (Star Schema: FactTransactions, DimProduct, DimCustomer, DimDate)
2. Data_Flow_Diagram.png (End-to-end data pipeline from raw ingestion to Power BI)
"""

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

def generate_star_schema_diagram(output_path):
    fig, ax = plt.subplots(figsize=(14, 9), dpi=300)
    ax.set_facecolor("#F8F9FA")
    fig.patch.set_facecolor("#FFFFFF")
    
    # Title
    plt.title("Market Basket Analysis - Relational Star Schema Architecture", 
              fontsize=18, fontweight="bold", pad=25, color="#1A2530")
    
    # Helper to draw table box
    def draw_table(x, y, w, h, title, columns, header_color="#2B4C7E", body_color="#FFFFFF"):
        # Header box
        header_rect = patches.FancyBboxPatch((x, y + h - 0.7), w, 0.7, 
                                            boxstyle="round,pad=0.02,rounding_size=0.1",
                                            facecolor=header_color, edgecolor="#1B365D", linewidth=1.5)
        ax.add_patch(header_rect)
        ax.text(x + w/2, y + h - 0.35, title, color="white", fontsize=11, fontweight="bold",
                ha="center", va="center")
        
        # Body box
        body_rect = patches.FancyBboxPatch((x, y), w, h - 0.7,
                                          boxstyle="round,pad=0.02,rounding_size=0.1",
                                          facecolor=body_color, edgecolor="#B0BEC5", linewidth=1.2)
        ax.add_patch(body_rect)
        
        # Column text
        line_y = y + h - 1.1
        for col, col_type, is_pk, is_fk in columns:
            prefix = "[PK] " if is_pk else ("[FK] " if is_fk else "     ")
            weight = "bold" if is_pk or is_fk else "normal"
            color = "#C0392B" if is_pk else ("#2980B9" if is_fk else "#2C3E50")
            ax.text(x + 0.25, line_y, f"{prefix}{col}", fontsize=9.5, fontweight=weight, color=color, va="center")
            ax.text(x + w - 0.25, line_y, col_type, fontsize=8.5, color="#7F8C8D", ha="right", va="center")
            line_y -= 0.42

    # Dimensions
    # DimProduct (Left)
    prod_cols = [
        ("ProductID", "VARCHAR2(20)", True, False),
        ("ProductName", "VARCHAR2(150)", False, False),
        ("Category", "VARCHAR2(50)", False, False),
        ("UnitPrice", "NUMBER(10,2)", False, False)
    ]
    draw_table(0.8, 5.2, 3.8, 2.8, "DIM_PRODUCT", prod_cols, "#1E88E5")
    
    # DimCustomer (Top Right)
    cust_cols = [
        ("CustomerID", "VARCHAR2(20)", True, False),
        ("CustomerType", "VARCHAR2(30)", False, False)
    ]
    draw_table(9.4, 6.0, 3.6, 2.0, "DIM_CUSTOMER", cust_cols, "#43A047")
    
    # DimDate (Bottom Right)
    date_cols = [
        ("DateKey", "NUMBER(8)", True, False),
        ("FullDate", "DATE", False, False),
        ("Year", "NUMBER(4)", False, False),
        ("Month", "NUMBER(2)", False, False),
        ("MonthName", "VARCHAR2(20)", False, False),
        ("DayOfWeek", "VARCHAR2(20)", False, False),
        ("Quarter", "VARCHAR2(5)", False, False)
    ]
    draw_table(9.4, 1.0, 3.6, 4.0, "DIM_DATE", date_cols, "#8E24AA")
    
    # FactTransactions (Center)
    fact_cols = [
        ("TransactionLineID", "NUMBER", True, False),
        ("InvoiceNo", "VARCHAR2(20)", False, False),
        ("ProductID", "VARCHAR2(20)", False, True),
        ("CustomerID", "VARCHAR2(20)", False, True),
        ("DateKey", "NUMBER(8)", False, True),
        ("TransactionTime", "TIMESTAMP", False, False),
        ("Quantity", "NUMBER(10)", False, False),
        ("UnitPrice", "NUMBER(10,2)", False, False),
        ("LineTotal", "NUMBER(12,2)", False, False),
        ("BasketSize", "NUMBER(6)", False, False)
    ]
    draw_table(4.9, 1.8, 4.2, 5.4, "FACT_TRANSACTIONS", fact_cols, "#D84315")
    
    # Relationship arrows
    # DimProduct -> Fact (1 to Many)
    ax.annotate("", xy=(4.9, 6.2), xytext=(4.6, 6.2),
                arrowprops=dict(arrowstyle="->", lw=2, color="#1E88E5"))
    ax.text(4.75, 6.35, "1 : N", fontsize=9, fontweight="bold", color="#1E88E5", ha="center")
    
    # DimCustomer -> Fact (1 to Many)
    ax.annotate("", xy=(9.1, 5.8), xytext=(9.4, 6.8),
                arrowprops=dict(arrowstyle="->", lw=2, color="#43A047"))
    ax.text(9.25, 6.45, "1 : N", fontsize=9, fontweight="bold", color="#43A047", ha="center")
    
    # DimDate -> Fact (1 to Many)
    ax.annotate("", xy=(9.1, 3.2), xytext=(9.4, 3.2),
                arrowprops=dict(arrowstyle="->", lw=2, color="#8E24AA"))
    ax.text(9.25, 3.35, "1 : N", fontsize=9, fontweight="bold", color="#8E24AA", ha="center")
    
    # Legend
    legend_rect = patches.FancyBboxPatch((0.8, 1.0), 3.8, 3.2, boxstyle="round,pad=0.02,rounding_size=0.1",
                                          facecolor="#FFFFFF", edgecolor="#CFD8DC", linewidth=1.2)
    ax.add_patch(legend_rect)
    ax.text(2.7, 3.85, "SCHEMA SPECIFICATIONS", fontsize=10, fontweight="bold", ha="center", color="#37474F")
    ax.text(1.0, 3.45, "- Fact Table: Grain = 1 item per invoice", fontsize=8.5, color="#455A64")
    ax.text(1.0, 3.10, "- Multi-item filtering: BasketSize >= 2", fontsize=8.5, color="#455A64")
    ax.text(1.0, 2.75, "- Cardinality: Standard Star Schema 1:N", fontsize=8.5, color="#455A64")
    ax.text(1.0, 2.40, "- Redundant scan deduplication enforced", fontsize=8.5, color="#455A64")
    ax.text(1.0, 2.05, "- Power BI & SQL Direct Import Ready", fontsize=8.5, color="#455A64")
    ax.text(1.0, 1.70, "- [PK] Primary Key | [FK] Foreign Key", fontsize=8.5, fontweight="bold", color="#D32F2F")
    ax.text(1.0, 1.35, "- Ingestion via Oracle SQLLDR / Wizard", fontsize=8.5, color="#455A64")

    ax.set_xlim(0, 13.5)
    ax.set_ylim(0.5, 8.8)
    ax.axis("off")
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"Generated Star Schema Diagram at: {output_path}")

def generate_data_flow_diagram(output_path):
    fig, ax = plt.subplots(figsize=(14, 8), dpi=300)
    ax.set_facecolor("#FAFAFA")
    fig.patch.set_facecolor("#FFFFFF")
    
    plt.title("Market Basket Analysis - End-to-End Data Pipeline & Architecture", 
              fontsize=18, fontweight="bold", pad=25, color="#1A2530")
    
    stages = [
        {"x": 0.8, "y": 4.5, "w": 2.2, "h": 2.2, "title": "1. RAW INGESTION", 
         "lines": ["Retail Transaction CSV", "8,189 Raw Records", "Duplicates & Returns", "Guest Checkouts"], "color": "#E74C3C"},
        {"x": 3.7, "y": 4.5, "w": 2.3, "h": 2.2, "title": "2. PYTHON AUDIT", 
         "lines": ["Pandas & NumPy Cleaning", "Name Imputation", "Deduplicate in Basket", "Flag Single & Rare Items"], "color": "#3498DB"},
        {"x": 6.7, "y": 4.5, "w": 2.4, "h": 2.2, "title": "3. ORACLE SQL WAREHOUSE", 
         "lines": ["Star Schema (Fact/Dims)", "SQL Self-Joins", "Support / Conf / Lift", "PBI Optimized Views"], "color": "#F39C12"},
        {"x": 9.8, "y": 4.5, "w": 2.4, "h": 2.2, "title": "4. APRIORI ENGINE", 
         "lines": ["Mlxtend Apriori", "Itemset Generation", "Association Rules", "100% SQL Parity PASS"], "color": "#9B59B6"},
        {"x": 5.2, "y": 1.2, "w": 3.5, "h": 2.2, "title": "5. POWER BI DASHBOARD (4 Pages)", 
         "lines": ["Executive Overview KPIs", "Top 10 Association Analysis", "Product Relationship Matrix", "Data Quality & Audit Center"], "color": "#27AE60"},
    ]
    
    for stg in stages:
        box = patches.FancyBboxPatch((stg["x"], stg["y"]), stg["w"], stg["h"],
                                     boxstyle="round,pad=0.03,rounding_size=0.15",
                                     facecolor="#FFFFFF", edgecolor=stg["color"], linewidth=2.5)
        ax.add_patch(box)
        
        header_bar = patches.FancyBboxPatch((stg["x"], stg["y"] + stg["h"] - 0.55), stg["w"], 0.55,
                                           boxstyle="round,pad=0.01,rounding_size=0.1",
                                           facecolor=stg["color"], edgecolor=stg["color"])
        ax.add_patch(header_bar)
        ax.text(stg["x"] + stg["w"]/2, stg["y"] + stg["h"] - 0.28, stg["title"],
                color="white", fontsize=9.5, fontweight="bold", ha="center", va="center")
        
        ly = stg["y"] + stg["h"] - 0.95
        for ln in stg["lines"]:
            ax.text(stg["x"] + stg["w"]/2, ly, ln, fontsize=8.5, ha="center", va="center", color="#2C3E50")
            ly -= 0.35

    # Connectors
    # 1 -> 2
    ax.annotate("", xy=(3.65, 5.6), xytext=(3.05, 5.6),
                arrowprops=dict(arrowstyle="->", lw=2.5, color="#7F8C8D"))
    # 2 -> 3
    ax.annotate("", xy=(6.65, 5.6), xytext=(6.05, 5.6),
                arrowprops=dict(arrowstyle="->", lw=2.5, color="#7F8C8D"))
    # 3 -> 4
    ax.annotate("", xy=(9.75, 5.6), xytext=(9.15, 5.6),
                arrowprops=dict(arrowstyle="<->", lw=2.5, color="#E67E22"))
    ax.text(9.45, 5.85, "SQL & Python\nParity Test", fontsize=8, fontweight="bold", color="#D35400", ha="center")
    
    # 3 & 4 down to 5
    ax.annotate("", xy=(6.95, 3.45), xytext=(7.9, 4.45),
                arrowprops=dict(arrowstyle="->", lw=2.5, color="#27AE60"))
    
    ax.set_xlim(0, 13.0)
    ax.set_ylim(0.5, 7.8)
    ax.axis("off")
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"Generated Data Flow Diagram at: {output_path}")

if __name__ == "__main__":
    diag_dir = r"C:\Users\kumar\OneDrive\Desktop\class\project\hcl\Market-Basket-Analysis\diagrams"
    os.makedirs(diag_dir, exist_ok=True)
    generate_star_schema_diagram(os.path.join(diag_dir, "ER_Star_Schema.png"))
    generate_data_flow_diagram(os.path.join(diag_dir, "Data_Flow_Diagram.png"))
