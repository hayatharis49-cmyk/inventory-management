# Flask REST API for the Inventory Management System
# Author: Haris
# This file serves inventory data through HTTP endpoints
# Run this file to start the API server on http://127.0.0.1:5000
# Test endpoints using Postman or any HTTP client

from flask import Flask, request, jsonify
from inventory import product, inventory
from analysis import total_inventory_value, low_stock_summary

# create Flask app
app = Flask(__name__)

# create inventory object and load existing data from CSV
inv = inventory()
try:
    inv.load_from_csv()
except:
    pass


# GET /products - return all products as JSON list
@app.route("/products", methods=["GET"])
def return_products():
    result = [p.__dict__ for p in inv.products]
    return jsonify(result)


# GET /products/<id> - return one product by ID or 404 if not found
@app.route("/products/<int:product_id>", methods=["GET"])
def get_one_product(product_id):
    data = inv.get_product(product_id)
    if data:
        return jsonify(data.__dict__)
    else:
        return jsonify({"error": "product not found"}), 404


# POST add a new product from JSON body
# expects JSON with product_id, name, category, price, quantity, reorder_value
@app.route("/products", methods=["POST"])
def add_product():
    data = request.get_json()
    if not data:
        return jsonify({"error": "need json data"}), 400
    # convert JSON dictionary to Product object before adding
    p = product(data["product_id"],
                data["name"],
                data["category"],
                data["price"],
                data["quantity"],
                data["reorder_value"])
    inv.add_product(p)
    return jsonify({"message": "product added successfully",
                    "product": data}), 201


# DELETE /products/<id> - delete a product by ID
@app.route("/products/<int:product_id>", methods=["DELETE"])
def delete_product(product_id):
    data = next((p for p in inv.products if p.product_id == product_id), None)
    if not data:
        return jsonify({"error": "product not available"}), 404
    inv.remove_product(product_id)
    return jsonify({"message": "product deleted successfully",
                    "product_id": product_id}), 200


# GET /analysis/total - return total inventory value
@app.route("/analysis/total", methods=["GET"])
def total():
    total_value = total_inventory_value(inv)
    return jsonify({"total_value": float(total_value)})


# GET /analysis/low_stock - return all products with low stock
@app.route("/analysis/low_stock", methods=["GET"])
def low_stock():
    stock = low_stock_summary(inv)
    result = stock.to_dict(orient="records")
    return jsonify(result)


# run the Flask development server
if __name__ == "__main__":
    app.run(debug=True)
