S# Sales Data Analysis Project
**The Developers Arena - Intern Task**

## 📋 Project Overview
This project performs comprehensive sales data analysis to identify key business metrics including total sales, best-selling products, and generates detailed insights.

## ✅ Technical Requirements Implemented

✓ **Uses pandas** for data loading and analysis  
✓ **Handles missing values** appropriately using median imputation  
✓ **Calculates 6+ metrics** (exceeds requirement of 3):
  - Total Sales Revenue
  - Best-Selling Product (by quantity)
  - Most Profitable Product (by revenue)
  - Average Order Value
  - Sales by Category
  - Sales by Region

✓ **Creates clean, formatted report** with insights  
✓ **Includes detailed comments** explaining each step  

## 📁 Project Files

- `sales_data.csv` - Sample sales dataset with 30 transactions
- `sales_analysis.py` - Complete analysis script
- `sales_analysis_report.txt` - Generated report output
- `README.md` - This documentation file

## 🚀 How to Run

### Prerequisites
```bash
pip install pandas numpy
```

### Execution
```bash
python sales_analysis.py
```

## 📊 Analysis Workflow

### Day 1: Setup & Load Data
- Installs/imports pandas
- Loads CSV data
- Verifies successful loading

### Day 2: Explore Data
- Checks dataset shape (rows × columns)
- Displays column names and data types
- Shows preview of data
- Generates statistical summary

### Day 3: Clean Data
- Identifies missing values
- Fills missing quantities with median value
- Removes duplicate records
- Validates data cleanliness

### Day 4: Analyze Sales
- Calculates revenue (Quantity × Price)
- Identifies best-selling product
- Finds most profitable product
- Computes average order value
- Analyzes sales by category
- Analyzes sales by region
- Ranks top 5 products

### Day 5: Create Report
- Generates formatted text report
- Includes executive summary
- Presents key findings
- Visualizes category performance
- Shows regional breakdown
- Provides actionable insights
- Saves report to file

## 📈 Sample Results

**Total Revenue:** $41,169.36  
**Best-Selling Product:** Mouse (90 units)  
**Most Profitable Product:** Laptop ($26,099.71)  
**Average Order Value:** $1,583.44  

**Category Breakdown:**
- Electronics: 86.6% of revenue
- Furniture: 13.4% of revenue

**Regional Performance:**
- North: 37.1%
- South: 32.3%
- East: 19.4%
- West: 11.3%

## 💡 Key Insights

1. **Electronics dominance** - Accounts for 86.6% of total revenue
2. **Volume vs. Profit** - Mouse leads in units sold, but Laptop generates most revenue
3. **Regional opportunities** - North region performs best, while West has growth potential
4. **Product focus** - Laptop should be prioritized in marketing due to high profitability

## 🎯 Skills Demonstrated

- Data loading and exploration with pandas
- Data cleaning and preprocessing
- Missing value handling
- Statistical analysis
- Business metrics calculation
- Report generation
- Code documentation
- Professional formatting

## 📝 Code Structure

The code is organized into clear functions following the 5-day structure:
- `load_data()` - Data loading
- `explore_data()` - Data exploration
- `clean_data()` - Data cleaning
- `analyze_sales()` - Sales analysis
- `create_report()` - Report generation
- `main()` - Orchestration

Each function includes:
- Docstrings explaining purpose
- Input/output specifications
- Detailed inline comments
- Error handling

## 🔄 Customization

To analyze your own data:

1. Replace `sales_data.csv` with your dataset
2. Ensure columns: Date, Product, Category, Quantity, Price, Region
3. Run `python sales_analysis.py`
4. View results in `sales_analysis_report.txt`

## 📞 About

Created as part of The Developers Arena internship program.  
Demonstrates data analysis skills using Python and pandas.

---

**Status:** ✅ All requirements met and exceeded  
**Last Updated:** 2026-05-11
