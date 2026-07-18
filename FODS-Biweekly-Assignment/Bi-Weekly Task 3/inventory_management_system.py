'''
Program: inventory_management_system.py
Description: A basic Inventory Management System built with OOP
concepts. A Product class encapsulates individual product data, and a
Warehouse class manages a collection of products with functionality to
add a new product, update stock levels, and search for a product by
ID. Product data is persisted to 'warehouse.csv' using file handling,
with exception handling for file access errors.
'''

import csv
import os

FIELDNAMES = ["product_id", "product_name", "quantity"]


class Product:
    """Represents a single product. Attributes are 'protected' (encapsulated)
    using a leading underscore, accessed via properties/methods."""

    def __init__(self, product_id, product_name, quantity):
        self._product_id = product_id
        self._product_name = product_name
        self._quantity = int(quantity)

    @property
    def product_id(self):
        return self._product_id

    @property
    def product_name(self):
        return self._product_name

    @property
    def quantity(self):
        return self._quantity

    def update_quantity(self, new_quantity):
        """Encapsulated method to safely update stock levels."""
        self._quantity = int(new_quantity)

    def to_dict(self):
        return {
            "product_id": self._product_id,
            "product_name": self._product_name,
            "quantity": self._quantity
        }

    def __str__(self):
        return (f"ID: {self._product_id} | Name: {self._product_name} "
                f"| Stock: {self._quantity}")


class Warehouse:
    """Manages a collection of Product objects, backed by a CSV file."""

    def __init__(self, filename="warehouse.csv"):
        self.filename = filename
        self.products = self._load_products()

    def _load_products(self):
        """Loads existing products from the CSV file, if it exists."""
        products = []
        try:
            with open(self.filename, "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    products.append(Product(row["product_id"], row["product_name"], row["quantity"]))
        except FileNotFoundError:

            pass
        return products

    def _save_products(self):
        """Writes the current product list back to the CSV file."""
        try:
            with open(self.filename, "w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
                writer.writeheader()
                for product in self.products:
                    writer.writerow(product.to_dict())
        except PermissionError:
            print(f"Error: Unable to write to '{self.filename}'. "
                  f"Check file permissions.")

    def add_product(self, product_id, product_name, quantity):
        """Adds a new product to the warehouse and saves to file."""
        new_product = Product(product_id, product_name, quantity)
        self.products.append(new_product)
        self._save_products()
        print(f"Product '{product_name}' added successfully.")

    def update_stock(self, product_id, new_quantity):
        """Updates the stock level for an existing product."""
        for product in self.products:
            if product.product_id == product_id:
                product.update_quantity(new_quantity)
                self._save_products()
                print(f"Stock for '{product.product_name}' updated to {new_quantity}.")
                return
        print(f"No product found with ID '{product_id}'.")

    def search_product(self, product_id):
        """Searches for a product by its ID and displays its details."""
        for product in self.products:
            if product.product_id == product_id:
                print(f"\nProduct Found -> {product}")
                return product
        print(f"No product found with ID '{product_id}'.")
        return None


def main():
    warehouse = Warehouse()

    while True:
        print("\n--- Inventory Management System ---")
        print("1. Add New Product")
        print("2. Update Stock Level")
        print("3. Search for a Product")
        print("4. Exit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            product_id = input("Product ID: ").strip()
            product_name = input("Product Name: ").strip()
            quantity = input("Initial Quantity: ").strip()
            warehouse.add_product(product_id, product_name, quantity)

        elif choice == "2":
            product_id = input("Product ID to update: ").strip()
            new_quantity = input("New Quantity: ").strip()
            warehouse.update_stock(product_id, new_quantity)

        elif choice == "3":
            product_id = input("Product ID to search for: ").strip()
            warehouse.search_product(product_id)

        elif choice == "4":
            print("Exiting Inventory Management System. Goodbye!")
            break

        else:
            print("Invalid choice. Please select 1-4.")


if __name__ == "__main__":
    main()
