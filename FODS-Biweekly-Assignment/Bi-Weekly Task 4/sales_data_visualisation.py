'''
Program: sales_data_visualisation.py
Description: Reads sales data from 'sales_data.csv' using Pandas and
generates scatter plots using Matplotlib for four relationships:
Quantity vs. Unit Price, Discount vs. Total Sales, Rating vs. Total
Sales, and Store Location vs. Revenue. Each chart is displayed and
also saved as a PNG image file.
'''

import pandas as pd
import matplotlib.pyplot as plt


def load_data(filename="sales_data.csv"):
    """Loads the sales data CSV into a Pandas DataFrame."""
    try:
        return pd.read_csv(filename)
    except FileNotFoundError:
        print(f"Error: '{filename}' was not found in the current directory.")
        return None


def plot_quantity_vs_unit_price(df):
    """Scatter plot: Quantity vs. Unit Price."""
    plt.figure(figsize=(7, 5))
    plt.scatter(df["Quantity"], df["Unit_Price"], color="royalblue")
    plt.title("Quantity vs. Unit Price")
    plt.xlabel("Quantity")
    plt.ylabel("Unit Price (£)")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig("scatter_quantity_vs_unit_price.png")
    plt.show()


def plot_discount_vs_total_sales(df):
    """Scatter plot: Discount vs. Total Sales."""
    plt.figure(figsize=(7, 5))
    plt.scatter(df["Discount"], df["Total_Sales"], color="seagreen")
    plt.title("Discount vs. Total Sales")
    plt.xlabel("Discount")
    plt.ylabel("Total Sales (£)")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig("scatter_discount_vs_total_sales.png")
    plt.show()


def plot_rating_vs_total_sales(df):
    """Scatter plot: Rating vs. Total Sales."""
    plt.figure(figsize=(7, 5))
    plt.scatter(df["Rating"], df["Total_Sales"], color="darkorange")
    plt.title("Rating vs. Total Sales")
    plt.xlabel("Rating")
    plt.ylabel("Total Sales (£)")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig("scatter_rating_vs_total_sales.png")
    plt.show()


def plot_store_location_vs_revenue(df):
    """Scatter plot: Store Location vs. Revenue."""
    plt.figure(figsize=(8, 5))
    plt.scatter(df["Store_Location"], df["Revenue"], color="crimson")
    plt.title("Store Location vs. Revenue")
    plt.xlabel("Store Location")
    plt.ylabel("Revenue (£)")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig("scatter_store_location_vs_revenue.png")
    plt.show()


def main():
    df = load_data("sales_data.csv")

    if df is None:
        return

    print(f"Loaded {len(df)} rows from sales_data.csv.\n")
    print(df.head())

    plot_quantity_vs_unit_price(df)
    plot_discount_vs_total_sales(df)
    plot_rating_vs_total_sales(df)
    plot_store_location_vs_revenue(df)

    print("\nAll four scatter plots have been generated and saved as PNG files.")


if __name__ == "__main__":
    main()
