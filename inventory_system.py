"""Inventory Management System"""

import json
from datetime import datetime

# Global variable
stock_data = {}


def add_item(item="default", qty=0, logs=None):
    if logs is None:
        logs = []

    if not isinstance(item, str) or not isinstance(qty, (int, float)):
        print(f"Invalid input types: item={item}, qty={qty}")
        return

    if qty < 0:
        print(f"Invalid quantity: {qty}. Quantity must be positive.")
        return

    stock_data[item] = stock_data.get(item, 0) + qty
    logs.append(f"{datetime.now()}: Added {qty} of {item}")


def remove_item(item, qty):
    """Remove quantity from inventory safely"""
    try:
        if not isinstance(qty, (int, float)) or qty <= 0:
            raise ValueError("Quantity must be a positive number")

        if item not in stock_data:
            raise KeyError(f"{item} not found in stock")

        stock_data[item] -= qty
        if stock_data[item] <= 0:
            del stock_data[item]

    except (KeyError, ValueError, TypeError) as e:
        print(f"Error removing item: {e}")


def get_qty(item):
    """Return the quantity of a given item"""
    return stock_data.get(item, 0)


def load_data(file="inventory.json"):
    """Load stock data from file"""
    global stock_data
    try:
        with open(file, "r", encoding="utf-8") as f:
            stock_data = json.load(f)
    except FileNotFoundError:
        print("Inventory file not found. Starting with empty stock.")


def save_data(file="inventory.json"):
    """Save stock data to file"""
    with open(file, "w", encoding="utf-8") as f:
        json.dump(stock_data, f, indent=4)


def print_data():
    """Print all stock items"""
    print("Items Report")
    for item, qty in stock_data.items():
        print(f"{item} -> {qty}")


def check_low_items(threshold=5):
    """Return items below threshold"""
    return [item for item, qty in stock_data.items() if qty < threshold]


def main():
    """Main function to test inventory system"""
    add_item("apple", 10)
    # Adds negative quantity (can be refined but kept for validation demo)
    add_item("banana", -2)
    add_item(123, "ten")  # Invalid input, handled
    remove_item("apple", 3)
    remove_item("orange", 1)
    print(f"Apple stock: {get_qty('apple')}")
    print(f"Low items: {check_low_items()}")
    save_data()
    load_data()
    print_data()
    # Removed eval() for safety


if __name__ == "__main__":
    main()
