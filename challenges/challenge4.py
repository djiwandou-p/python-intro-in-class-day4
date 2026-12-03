# Challenge 4: Inventory system

inventory = [
    {"name": "Laptop", "price": 7000000, "quantity": 3},
    {"name": "Mouse", "price": 150000, "quantity": 20},
    {"name": "Keyboard", "price": 350000, "quantity": 2},
    {"name": "Monitor", "price": 2500000, "quantity": 8},
    {"name": "Webcam", "price": 600000, "quantity": 4},
]


def total_inventory_value(products):
    """Sum of price * quantity for all products."""
    total = 0
    for product in products:
        total += product["price"] * product["quantity"]
    return total


def find_low_stock(products, threshold=5):
    """Return products whose quantity is below the threshold."""
    low_stock = []
    for product in products:
        if product["quantity"] < threshold:
            low_stock.append(product)
    return low_stock


def print_inventory_report(products):
    print("=== Inventory Report ===")
    print(f"{'Name':<10} {'Price':>12} {'Qty':>5} {'Value':>14}")
    print("-" * 44)
    for p in products:
        value = p["price"] * p["quantity"]
        print(f"{p['name']:<10} {p['price']:>12,} {p['quantity']:>5} {value:>14,}")
    print("-" * 44)
    print(f"{'Total':<10} {'':>12} {'':>5} {total_inventory_value(products):>14,}")


if __name__ == "__main__":
    print_inventory_report(inventory)

    print("\nLow stock (quantity < 5):")
    for product in find_low_stock(inventory):
        print(f"- {product['name']}: {product['quantity']} left")