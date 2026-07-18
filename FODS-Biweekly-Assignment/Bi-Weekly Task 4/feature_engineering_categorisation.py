'''
Program: feature_engineering_categorisation.py
Description: Loads sales data into a Pandas DataFrame and creates two
new columns: Tax_Amount (15% of Total_Sales) and Sales_Category
(a label based on the Total_Sales value: "Low Volume", "Standard",
"High Performance", or "Executive Tier").
'''

import pandas as pd


def categorise_sales(total_sales):
    """Returns a category label based on the Total_Sales value."""
    if total_sales < 500:
        return "Low Volume"
    elif total_sales < 2_000:
        return "Standard"
    elif total_sales < 5_000:
        return "High Performance"
    else:
        return "Executive Tier"


def add_engineered_features(filename="sales_data.csv"):
    """Loads the sales data and adds Tax_Amount and Sales_Category columns."""

    try:
        df = pd.read_csv(filename)
    except FileNotFoundError:
        print(f"Error: '{filename}' was not found in the current directory.")
        return None

    # Tax_Amount: 15% of Total_Sales
    df["Tax_Amount"] = round(df["Total_Sales"] * 0.15, 2)

    df["Sales_Category"] = df["Total_Sales"].apply(categorise_sales)

    return df


def main():
    df = add_engineered_features("sales_data.csv")

    if df is None:
        return

    print("Data with new engineered columns (Tax_Amount, Sales_Category):\n")
    print(df[["Order_ID", "Total_Sales", "Tax_Amount", "Sales_Category"]].to_string(index=False))

    print("\nSales_Category counts:")
    print(df["Sales_Category"].value_counts())


    output_filename = "sales_data_with_features.csv"
    df.to_csv(output_filename, index=False)
    print(f"\nEnriched dataset saved to '{output_filename}'.")


if __name__ == "__main__":
    main()
