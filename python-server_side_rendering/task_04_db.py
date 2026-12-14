#!/usr/bin/python3
"""Flask app displaying products from JSON, CSV or SQLite sources."""
import csv
import json
import sqlite3

from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def home():
    """Render the home page."""
    return render_template("index.html")


@app.route("/about")
def about():
    """Render the about page."""
    return render_template("about.html")


@app.route("/contact")
def contact():
    """Render the contact page."""
    return render_template("contact.html")


@app.route("/items")
def items():
    """Render the list of items read from items.json."""
    try:
        with open("items.json", "r", encoding="utf-8") as f:
            data = json.load(f)
        item_list = data.get("items", [])
    except (OSError, ValueError):
        item_list = []
    return render_template("items.html", items=item_list)


def read_json(path="products.json"):
    """Return the list of products stored in a JSON file."""
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def read_csv(path="products.csv"):
    """Return the list of products stored in a CSV file."""
    products = []
    with open(path, "r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            products.append({"id": int(row["id"]), "name": row["name"],
                             "category": row["category"],
                             "price": float(row["price"])})
    return products


def read_sql(path="products.db"):
    """Return the list of products stored in the SQLite Products table."""
    conn = sqlite3.connect(path)
    try:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            "SELECT id, name, category, price FROM Products").fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()


@app.route("/products")
def products():
    """Display products from the chosen source, optionally filtered by id."""
    source = request.args.get("source")
    product_id = request.args.get("id")
    readers = {"json": read_json, "csv": read_csv,
               "sql": read_sql}
    if source not in readers:
        return render_template("product_display.html", error="Wrong source")
    try:
        data = readers[source]()
    except Exception:
        return render_template("product_display.html",
                               error="Error reading data")
    if product_id is not None:
        try:
            wanted = int(product_id)
        except ValueError:
            wanted = None
        data = [p for p in data if int(p["id"]) == wanted]
        if not data:
            return render_template("product_display.html",
                                   error="Product not found")
    return render_template("product_display.html", products=data)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
