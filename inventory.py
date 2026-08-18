# Inventory Management System
# This file contains the Product and Inventory classes
# Product stores information about a single product
# Inventory manages a collection of products and handles CSV storage

import pandas as pd

# Product class represents a single product in the inventory
class product():

    # initialise the product with all its details
    def __init__(self, product_id, name, category,
                 price, quantity, reorder_value):
        self.product_id = product_id
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity
        self.reorder_value = reorder_value

    # return a readable description of the product
    def __str__(self):
        return (f"product {self.product_id} is a {self.name} in {self.category}."
                f"costs {self.price} we have {self.quantity},"
                f"and we reorder when drops below {self.reorder_value}.")

    # return True if stock is at or below reorder level
    def is_low_stock(self):
        return self.quantity <= self.reorder_value

    # convert product to dictionary for saving and JSON responses
    def to_dict(self):
        return {"product_id": self.product_id,
                "name": self.name,
                "category": self.category,
                "price": self.price,
                "quantity": self.quantity,
                "reorder_value": self.reorder_value}


# Inventory class manages all products and handles file storage
class inventory():

    # initialise with empty product list and CSV filename
    def __init__(self, file_name="inventory.csv"):
        self.file_name = file_name
        self.products = []

    # add a new product to the inventory
    def add_product(self, product):
        self.products.append(product)

    # remove a product by its ID using list comprehension
    def remove_product(self, product_id):
        self.products = [p for p in self.products if p.product_id != product_id]

    # find a product by ID and update its quantity
    def update_quantity(self, product_id, quantity):
        for p in self.products:
            if p.product_id == product_id:
                p.quantity = quantity
                break

    # find and return a single product by ID, return None if not found
    def get_product(self, product_id):
        for p in self.products:
            if p.product_id == product_id:
                return p
        return None

    # return the full list of all products
    def get_all_products(self):
        return self.products

    # return only products where stock is at or below reorder level
    def get_low_stock(self):
        return [p for p in self.products if p.is_low_stock()]

    # save all products to CSV file using pandas
    def save_to_csv(self):
        x = [p.__dict__ for p in self.products]
        df = pd.DataFrame(x)
        df.to_csv(self.file_name, index=False)

    # load products from CSV file and recreate Product objects
    def load_from_csv(self):
        try:
            df = pd.read_csv(self.file_name)
            if df.empty:
                print("file is empty")
            for index, row in df.iterrows():
                p = product(row["product_id"],
                            row["name"],
                            row["category"],
                            row["price"],
                            row["quantity"],
                            row["reorder_value"])
                self.products.append(p)
        except FileNotFoundError:
            print("No CSV file found! Add products and save first.")
        except pd.errors.EmptyDataError:
            print("CSV file is empty! Add products and save first.")
