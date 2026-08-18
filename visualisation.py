# Visualisation module for the Inventory Management System
# This file contains functions that create Matplotlib charts
# for visualising inventory data
# All functions accept an inventory object and display a chart

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from analysis import get_Dataframe, stock_value_by_category, most_expensive_products


# bar chart showing current stock quantity for each product
def plot_stock_levels(inv):
    df = get_Dataframe(inv)
    plt.figure(figsize=(10, 5))
    plt.bar(df["name"], df["quantity"], color="skyblue")
    plt.title("Stock Levels by Product")
    plt.xlabel("Product Name")
    plt.ylabel("Quantity in Stock")
    plt.tight_layout()
    plt.show()


# bar chart showing total stock value grouped by category
# uses stock_value_by_category from analysis module
def plot_stock_value_by_category(inv):
    category_value = stock_value_by_category(inv)
    plt.figure(figsize=(10, 5))
    plt.bar(category_value.index, category_value.values, color="red")
    plt.title("Stock Value by Category")
    plt.xlabel("Category")
    plt.ylabel("Total Value")
    plt.tight_layout()
    plt.show()


# pie chart showing the distribution of products across categories
def plot_category_distribution(inv):
    df = get_Dataframe(inv)
    category_distribution = df["category"].value_counts()
    plt.figure(figsize=(10, 5))
    plt.pie(category_distribution.values,
            labels=category_distribution.index,
            autopct="%1.1f%%",
            colors=["green", "red", "yellow"])
    plt.title("Category Distribution")
    plt.tight_layout()
    plt.show()


# bar chart showing top 5 most expensive products by price
# uses most_expensive_products from analysis module
def plot_most_expensive(inv):
    top_5 = most_expensive_products(inv)
    plt.figure(figsize=(10, 5))
    plt.bar(top_5["name"], top_5["price"], color="yellow")
    plt.title("Top 5 Most Expensive Products")
    plt.xlabel("Product")
    plt.ylabel("Price")
    plt.tight_layout()
    plt.show()
