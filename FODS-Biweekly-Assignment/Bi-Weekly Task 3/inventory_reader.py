'''
Program: inventory_reader.py
Description: Reads product data from 'inventory.csv' and displays the
contents in a neatly formatted table. Fields read: product_id,
product_name, category, price, and stock_quantity.
'''

import csv
import os


def read_inventory(filename="inventory.csv"):
    """Reads the CSV file and displays its contents as a formatted table."""

    if not os.path.exists(filename):
        print(f"Error: '{filename}' was not found in the current directory.")
        return

    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        header = f"{'Product ID':<12}{'Product Name':<20}{'Category':<15}{'Price':<10}{'Stock':<10}"
        print(header)
        print("-" * len(header))

        for row in reader:
            print(f"{row['product_id']:<12}{row['product_name']:<20}"
                  f"{row['category']:<15}£{float(row['price']):<9.2f}"
                  f"{row['stock_quantity']:<10}")


if __name__ == "__main__":
    read_inventory("inventory.csv")
