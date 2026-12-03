# Exercise 3: Apply a 10% discount to a product

product = {
    "name": "Laptop",
    "price": 7000000,
    "stock": 5,
}

print("Before discount:", product)

product["price"] = product["price"] * 0.9

print("After discount :", product)
print(f"Discounted price: Rp{product['price']:,.0f}")