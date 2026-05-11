"""
Sales Data Analysis Project
The Developers Arena - Intern Task

This script analyzes sales data to find total sales, best-selling products,
and generates a comprehensive report with insights.

Technical Requirements Implemented:
- Uses pandas for data loading and analysis
- Handles missing values appropriately
- Calculates multiple metrics (>3)
- Creates a clean, formatted report
- Includes detailed comments for each step
"""

import pandas as pd
import numpy as np
from datetime import datetime

# ============================================================================
# DAY 1: SETUP & LOAD DATA
# ============================================================================

def load_data(filename='sales_data.csv'):
    """
    Load the sales data from CSV file using pandas.
    
    Args:
        filename (str): Path to the CSV file
    
    Returns:
        DataFrame: Loaded sales data
    """
    print("=" * 70)
    print("DAY 1: LOADING DATA")
    print("=" * 70)
    
    try:
        # Load CSV file into pandas DataFrame
        df = pd.read_csv(filename)
        print(f"✓ Successfully loaded data from {filename}")
        print(f"✓ Total records loaded: {len(df)}")
        return df
    except FileNotFoundError:
        print(f"✗ Error: File '{filename}' not found!")
        return None
    except Exception as e:
        print(f"✗ Error loading data: {e}")
        return None


# ============================================================================
# DAY 2: EXPLORE DATA
# ============================================================================

def explore_data(df):
    """
    Explore the dataset structure, including shape, columns, and data types.
    
    Args:
        df (DataFrame): Sales data
    """
    print("\n" + "=" * 70)
    print("DAY 2: EXPLORING DATA")
    print("=" * 70)
    
    # Check the shape of the dataset (rows, columns)
    print(f"\n📊 Dataset Shape: {df.shape[0]} rows × {df.shape[1]} columns")
    
    # Display column names
    print(f"\n📋 Columns: {list(df.columns)}")
    
    # Check data types of each column
    print(f"\n🔍 Data Types:")
    print(df.dtypes)
    
    # Display first few rows to understand the data
    print(f"\n👀 First 5 Rows:")
    print(df.head())
    
    # Basic statistics for numerical columns
    print(f"\n📈 Statistical Summary:")
    print(df.describe())


# ============================================================================
# DAY 3: CLEAN DATA
# ============================================================================

def clean_data(df):
    """
    Clean the dataset by handling missing values and removing duplicates.
    
    Args:
        df (DataFrame): Raw sales data
    
    Returns:
        DataFrame: Cleaned sales data
    """
    print("\n" + "=" * 70)
    print("DAY 3: CLEANING DATA")
    print("=" * 70)
    
    # Create a copy to avoid modifying original data
    df_clean = df.copy()
    
    # Check for missing values
    print(f"\n🔍 Missing Values Before Cleaning:")
    missing_values = df_clean.isnull().sum()
    print(missing_values[missing_values > 0])
    
    # Handle missing values in Quantity column
    # Strategy: Fill with median quantity to avoid skewing the data
    if df_clean['Quantity'].isnull().any():
        median_quantity = df_clean['Quantity'].median()
        df_clean['Quantity'].fillna(median_quantity, inplace=True)
        print(f"\n✓ Filled missing Quantity values with median: {median_quantity}")
    
    # Remove any duplicate rows
    duplicates_before = len(df_clean)
    df_clean = df_clean.drop_duplicates()
    duplicates_removed = duplicates_before - len(df_clean)
    
    if duplicates_removed > 0:
        print(f"✓ Removed {duplicates_removed} duplicate rows")
    else:
        print("✓ No duplicate rows found")
    
    # Verify data is clean
    print(f"\n✓ Missing Values After Cleaning:")
    print(df_clean.isnull().sum().sum(), "total missing values")
    
    print(f"✓ Final dataset: {len(df_clean)} rows")
    
    return df_clean


# ============================================================================
# DAY 4: ANALYZE SALES
# ============================================================================

def analyze_sales(df):
    """
    Perform comprehensive sales analysis calculating multiple metrics.
    
    Args:
        df (DataFrame): Cleaned sales data
    
    Returns:
        dict: Dictionary containing all calculated metrics
    """
    print("\n" + "=" * 70)
    print("DAY 4: ANALYZING SALES")
    print("=" * 70)
    
    # Calculate Revenue for each transaction (Quantity × Price)
    df['Revenue'] = df['Quantity'] * df['Price']
    
    # METRIC 1: Total Sales Revenue
    total_revenue = df['Revenue'].sum()
    print(f"\n💰 METRIC 1 - Total Sales Revenue: ${total_revenue:,.2f}")
    
    # METRIC 2: Best-Selling Product (by quantity sold)
    product_quantities = df.groupby('Product')['Quantity'].sum().sort_values(ascending=False)
    best_selling_product = product_quantities.index[0]
    best_selling_quantity = product_quantities.iloc[0]
    print(f"\n🏆 METRIC 2 - Best-Selling Product: {best_selling_product}")
    print(f"   Units Sold: {best_selling_quantity:.0f}")
    
    # METRIC 3: Most Profitable Product (by total revenue)
    product_revenue = df.groupby('Product')['Revenue'].sum().sort_values(ascending=False)
    most_profitable_product = product_revenue.index[0]
    most_profitable_revenue = product_revenue.iloc[0]
    print(f"\n💎 METRIC 3 - Most Profitable Product: {most_profitable_product}")
    print(f"   Total Revenue: ${most_profitable_revenue:,.2f}")
    
    # METRIC 4: Average Order Value
    avg_order_value = df['Revenue'].mean()
    print(f"\n📊 METRIC 4 - Average Order Value: ${avg_order_value:,.2f}")
    
    # METRIC 5: Sales by Category
    category_sales = df.groupby('Category')['Revenue'].sum().sort_values(ascending=False)
    print(f"\n📦 METRIC 5 - Sales by Category:")
    for category, revenue in category_sales.items():
        percentage = (revenue / total_revenue) * 100
        print(f"   {category}: ${revenue:,.2f} ({percentage:.1f}%)")
    
    # METRIC 6: Sales by Region
    region_sales = df.groupby('Region')['Revenue'].sum().sort_values(ascending=False)
    print(f"\n🗺️ METRIC 6 - Sales by Region:")
    for region, revenue in region_sales.items():
        percentage = (revenue / total_revenue) * 100
        print(f"   {region}: ${revenue:,.2f} ({percentage:.1f}%)")
    
    # Additional Analysis: Top 5 Products by Revenue
    print(f"\n🌟 Top 5 Products by Revenue:")
    for i, (product, revenue) in enumerate(product_revenue.head().items(), 1):
        print(f"   {i}. {product}: ${revenue:,.2f}")
    
    # Store all metrics in a dictionary for the report
    metrics = {
        'total_revenue': total_revenue,
        'best_selling_product': best_selling_product,
        'best_selling_quantity': best_selling_quantity,
        'most_profitable_product': most_profitable_product,
        'most_profitable_revenue': most_profitable_revenue,
        'avg_order_value': avg_order_value,
        'category_sales': category_sales,
        'region_sales': region_sales,
        'product_revenue': product_revenue,
        'total_transactions': len(df)
    }
    
    return metrics


# ============================================================================
# DAY 5: CREATE REPORT
# ============================================================================

def create_report(df, metrics):
    """
    Generate a comprehensive, formatted sales report with insights.
    
    Args:
        df (DataFrame): Analyzed sales data
        metrics (dict): Calculated metrics from analysis
    """
    print("\n" + "=" * 70)
    print("DAY 5: GENERATING FINAL REPORT")
    print("=" * 70)
    
    # Create formatted report
    report = []
    report.append("\n")
    report.append("╔" + "=" * 68 + "╗")
    report.append("║" + " " * 20 + "SALES ANALYSIS REPORT" + " " * 27 + "║")
    report.append("║" + " " * 18 + "The Developers Arena Project" + " " * 21 + "║")
    report.append("╚" + "=" * 68 + "╝")
    report.append("")
    report.append(f"📅 Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append(f"📊 Analysis Period: {df['Date'].min()} to {df['Date'].max()}")
    report.append(f"📈 Total Transactions Analyzed: {metrics['total_transactions']}")
    report.append("")
    report.append("─" * 70)
    report.append("EXECUTIVE SUMMARY")
    report.append("─" * 70)
    report.append("")
    report.append(f"💰 Total Revenue Generated: ${metrics['total_revenue']:,.2f}")
    report.append(f"📦 Average Transaction Value: ${metrics['avg_order_value']:,.2f}")
    report.append("")
    report.append("─" * 70)
    report.append("KEY FINDINGS")
    report.append("─" * 70)
    report.append("")
    report.append(f"🏆 Best-Selling Product (by Units):")
    report.append(f"   → {metrics['best_selling_product']}")
    report.append(f"   → Total Units Sold: {metrics['best_selling_quantity']:.0f}")
    report.append("")
    report.append(f"💎 Most Profitable Product (by Revenue):")
    report.append(f"   → {metrics['most_profitable_product']}")
    report.append(f"   → Total Revenue: ${metrics['most_profitable_revenue']:,.2f}")
    report.append("")
    report.append("─" * 70)
    report.append("CATEGORY PERFORMANCE")
    report.append("─" * 70)
    report.append("")
    for category, revenue in metrics['category_sales'].items():
        percentage = (revenue / metrics['total_revenue']) * 100
        bar_length = int(percentage / 2)
        bar = "█" * bar_length
        report.append(f"{category:15} │ {bar} {percentage:.1f}%")
        report.append(f"{'':15} │ Revenue: ${revenue:,.2f}")
        report.append("")
    
    report.append("─" * 70)
    report.append("REGIONAL PERFORMANCE")
    report.append("─" * 70)
    report.append("")
    for region, revenue in metrics['region_sales'].items():
        percentage = (revenue / metrics['total_revenue']) * 100
        report.append(f"{region:10} → ${revenue:,.2f} ({percentage:.1f}%)")
    report.append("")
    
    report.append("─" * 70)
    report.append("TOP PERFORMING PRODUCTS")
    report.append("─" * 70)
    report.append("")
    for i, (product, revenue) in enumerate(metrics['product_revenue'].head().items(), 1):
        percentage = (revenue / metrics['total_revenue']) * 100
        report.append(f"{i}. {product:20} ${revenue:,.2f} ({percentage:.1f}%)")
    report.append("")
    
    report.append("─" * 70)
    report.append("INSIGHTS & RECOMMENDATIONS")
    report.append("─" * 70)
    report.append("")
    
    # Generate insights based on the data
    top_category = metrics['category_sales'].index[0]
    top_category_pct = (metrics['category_sales'].iloc[0] / metrics['total_revenue']) * 100
    
    report.append(f"✓ The {top_category} category dominates sales, accounting for")
    report.append(f"  {top_category_pct:.1f}% of total revenue.")
    report.append("")
    report.append(f"✓ {metrics['best_selling_product']} is the volume leader with")
    report.append(f"  {metrics['best_selling_quantity']:.0f} units sold.")
    report.append("")
    report.append(f"✓ Focus on promoting {metrics['most_profitable_product']} as it generates")
    report.append(f"  the highest revenue per product line.")
    report.append("")
    
    top_region = metrics['region_sales'].index[0]
    report.append(f"✓ The {top_region} region shows the strongest performance.")
    report.append(f"  Consider expanding marketing efforts in other regions.")
    report.append("")
    report.append("─" * 70)
    report.append("")
    
    # Print the report
    full_report = "\n".join(report)
    print(full_report)
    
    # Save report to file
    with open('/home/claude/sales_analysis_report.txt', 'w') as f:
        f.write(full_report)
    
    print("✓ Report saved to 'sales_analysis_report.txt'")
    
    return full_report


# ============================================================================
# MAIN EXECUTION
# ============================================================================

def main():
    """
    Main function to orchestrate the entire sales analysis workflow.
    """
    print("\n" + "╔" + "=" * 68 + "╗")
    print("║" + " " * 15 + "SALES DATA ANALYSIS PROJECT" + " " * 26 + "║")
    print("║" + " " * 20 + "The Developers Arena" + " " * 28 + "║")
    print("╚" + "=" * 68 + "╝\n")
    
    # Day 1: Load Data
    df = load_data('sales_data.csv')
    if df is None:
        return
    
    # Day 2: Explore Data
    explore_data(df)
    
    # Day 3: Clean Data
    df_clean = clean_data(df)
    
    # Day 4: Analyze Sales
    metrics = analyze_sales(df_clean)
    
    # Day 5: Create Report
    create_report(df_clean, metrics)
    
    print("\n" + "=" * 70)
    print("✓ ANALYSIS COMPLETE!")
    print("=" * 70)
    print("\n📁 Files created:")
    print("   - sales_data.csv (sample dataset)")
    print("   - sales_analysis_report.txt (detailed report)")
    print("\n🎉 Project successfully completed!")
    print("=" * 70 + "\n")


# Execute the analysis
if __name__ == "__main__":
    main()
