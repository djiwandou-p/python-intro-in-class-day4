# Case 2: Inventory System - Solution

products = [
    {"name": "Laptop", "price": 7000000, "quantity": 3},
    {"name": "Mouse", "price": 150000, "quantity": 20},
    {"name": "Keyboard", "price": 350000, "quantity": 2},
]


class ValidationError(ValueError):
    pass


def validate_product(product):
    if not isinstance(product, dict):
        raise ValidationError("Product must be a dictionary.")

    name = product.get("name")
    price = product.get("price")
    quantity = product.get("quantity")

    if not isinstance(name, str) or not name.strip():
        raise ValidationError("Product name must be a non-empty string.")

    if not isinstance(price, (int, float)) or isinstance(price, bool):
        raise ValidationError("Price must be a number.")

    if not isinstance(quantity, int) or isinstance(quantity, bool):
        raise ValidationError("Quantity must be an integer.")

    if price < 0:
        raise ValidationError("Price cannot be negative.")

    if quantity < 0:
        raise ValidationError("Quantity cannot be negative.")

    return {
        "name": name.strip(),
        "price": price,
        "quantity": quantity,
    }


def calculate_inventory_value(products):
    total_value = 0

    for product in products:
        validated_product = validate_product(product)
        total_value += validated_product["price"] * validated_product["quantity"]

    return total_value


def find_low_stock_products(products, threshold=5):
    low_stock_products = []

    for product in products:
        validated_product = validate_product(product)

        if validated_product["quantity"] < threshold:
            low_stock_products.append(validated_product)

    return low_stock_products


def sort_products(products, key, descending=False):
    if key not in {"name", "price", "quantity"}:
        raise ValueError("Key must be one of: name, price, quantity.")

    return sorted(
        products,
        key=lambda product: product[key],
        reverse=descending,
    )


if __name__ == "__main__":
    total_value = calculate_inventory_value(products)
    low_stock_products = find_low_stock_products(products)
    products_by_price = sort_products(products, "price", descending=True)

    print(f"Total inventory value: Rp{total_value:,}")

    print("\nLow stock products:")
    for product in low_stock_products:
        print(f"- {product['name']}: {product['quantity']} units")

    print("\nProducts sorted by price:")
    for product in products_by_price:
        print(f"- {product['name']}: Rp{product['price']:,}")