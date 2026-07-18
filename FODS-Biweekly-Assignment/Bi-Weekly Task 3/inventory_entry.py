'''
Program: inventory_entry.py
Description: Prompts the user to enter details for a new product and
appends the entry to 'inventory.csv'. All fields (product_id,
product_name, category, price, and stock_quantity) are validated to
ensure they are populated before being written to the file.
'''

import csv
import os

FIELDNAMES = ["product_id", "product_name", "category", "price", "stock_quantity"]


def get_valid_input(prompt):
    """Keeps asking until the user provides a non-empty value."""
    value = input(prompt).strip()
    while value == "":
        print("This field cannot be empty. Please try again.")
        value = input(prompt).strip()
    return value


def add_product(filename="inventory.csv"):
    """Collects a new product's details and appends them to the CSV file."""

    print("Enter the new product's details:")
    product_id = get_valid_input("Product ID: ")
    product_name = get_valid_input("Product Name: ")
    category = get_valid_input("Category: ")
    price = get_valid_input("Price: ")
    stock_quantity = get_valid_input("Stock Quantity: ")

    file_exists = os.path.exists(filename)

    with open(filename, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)

        if not file_exists or os.path.getsize(filename) == 0:
            writer.writeheader()

        writer.writerow({
            "product_id": product_id,
            "product_name": product_name,
            "category": category,
            "price": price,
            "stock_quantity": stock_quantity
        })

    print(f"\nProduct '{product_name}' was added successfully to {filename}.")


if __name__ == "__main__":
    add_product("inventory.csv")
