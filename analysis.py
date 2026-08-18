# Analysis module for the Inventory Management System
# Author: Haris
# This file contains functions that analyse inventory data
# using Pandas and NumPy
# All functions accept an inventory object and return results

import pandas as pd
import numpy as np
from inventory import product, inventory


# convert inventory products to a pandas DataFrame for analysis
def get_Dataframe(inv):
    data = [p.__dict__ for p in inv.products]
    df = pd.DataFrame(data)
    return df


# calculate the total value of all products in the inventory
# value = price multiplied by quantity for each product
def total_inventory_value(inv):
    df = get_Dataframe(inv)
    df["value"] = df["price"] * df["quantity"]
    total = df["value"].sum()
    return total


# calculate the average price of products grouped by category
def average_price_by_category(inv):
    df = get_Dataframe(inv)
    average_price = df.groupby("category")["price"].mean()
    return average_price


# return the top 5 most expensive products sorted by price
def most_expensive_products(inv):
    df = get_Dataframe(inv)
    expensive_products = df.sort_values("price", ascending=False).head(5)
    return expensive_products


# return products where quantity is at or below reorder level
# shows only name, quantity and reorder value columns
def low_stock_summary(inv):
    df = get_Dataframe(inv)
    low_stock = df[df["quantity"] <= df["reorder_value"]][["name", "quantity", "reorder_value"]]
    return low_stock


# calculate total stock value grouped by category
# stock value = price multiplied by quantity per category
def stock_value_by_category(inv):
    df = get_Dataframe(inv)
    df["total_value"] = df["price"] * df["quantity"]
    stock_value = df.groupby("category")["total_value"].sum()
    return stock_value


# return statistical summary of prices and quantities using NumPy
# includes max, min, mean and standard deviation for both
def inventory_statistics(inv):
    df = get_Dataframe(inv)
    return {"max price": np.max(df["price"]),
            "min price": np.min(df["price"]),
            "average price": np.mean(df["price"]),
            "std price": np.std(df["price"]),
            "max_quantity": np.max(df["quantity"]),
            "min_quantity": np.min(df["quantity"]),
            "avg_quantity": np.mean(df["quantity"]),
            "std_quantity": np.std(df["quantity"])}
