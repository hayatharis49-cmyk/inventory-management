# Inventory Management System

A Python project I built to practice and combine everything I have learned so far OOP, Pandas, NumPy, Matplotlib and Flask. The idea was to build something that actually works end to end, not just a script but a real system with multiple files working together.

## What it does

You can manage a product inventory through a command line menu. Add products, remove them, update stock levels, check what is running low and save everything to a CSV file so nothing is lost when you close the program.

On top of that there is a data analysis module that gives you insights like total inventory value, average prices by category and statistical summaries. There are also charts to visualise the data and a Flask API so the inventory can be accessed programmatically.

## Files

**inventory.py** -> the core of the project. Two classes: Product which represents a single item, and Inventory which manages the full collection. Handles saving and loading from CSV.

**analysis.py** -> data analysis using Pandas and NumPy. Functions for calculating total value, category breakdowns, most expensive products and statistical summaries.

**visualisation.py** -> four Matplotlib charts including bar charts for stock levels and category values, a pie chart for distribution and a chart for the most expensive products.

**main.py** -> the command line interface. A menu with 19 options covering everything from adding products to running analysis and displaying charts.

**api.py** -> a Flask REST API with 6 endpoints for getting, adding and deleting products and retrieving analysis results.

## How to run

Install dependencies:
bash
pip install pandas numpy matplotlib flask


Run the menu:
bash
python main.py


Run the API:
bash
python api.py


API runs at http://127.0.0.1:5000

## API endpoints


GET    /products              get all products
GET    /products/<id>         get one product
POST   /products              add a product
DELETE /products/<id>         delete a product
GET    /analysis/total        total inventory value
GET    /analysis/low_stock    low stock products


To add a product send a POST request with this JSON:
json
{
    "product_id": 1,
    "name": "keyboard",
    "category": "electronics",
    "price": 1200,
    "quantity": 50,
    "reorder_value": 10
}

## What I learned building this

Connecting multiple Python files together and understanding how data flows between them was the most valuable part. The OOP concepts clicked properly when I had to think about why Product objects need to stay as objects throughout the system and only convert to dictionaries at the API boundary.

## Author

Haris Hayat — [GitHub](https://github.com/hayatharis49-cmyk)
