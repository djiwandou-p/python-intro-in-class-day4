import sys
from pathlib import Path

import pytest

CURRENT_DIR = Path(__file__).resolve().parents[1]
sys.path.append(str(CURRENT_DIR))

from solution import (
    calculate_inventory_value,
    find_low_stock_products,
    sort_products,
    validate_product,
    ValidationError,
)


def test_calculate_inventory_value():
    products = [
        {"name": "Laptop", "price": 1000, "quantity": 2},
        {"name": "Mouse", "price": 100, "quantity": 3},
    ]

    assert calculate_inventory_value(products) == 2300


def test_calculate_inventory_value_rejects_negative_price():
    products = [{"name": "Laptop", "price": -1, "quantity": 2}]

    with pytest.raises(ValidationError):
        calculate_inventory_value(products)


def test_find_low_stock_products():
    products = [
        {"name": "Laptop", "price": 1000, "quantity": 3},
        {"name": "Mouse", "price": 100, "quantity": 10},
    ]

    low_stock_products = find_low_stock_products(products, threshold=5)

    assert len(low_stock_products) == 1
    assert low_stock_products[0]["name"] == "Laptop"


def test_sort_products_by_price_descending():
    products = [
        {"name": "Mouse", "price": 100, "quantity": 10},
        {"name": "Laptop", "price": 1000, "quantity": 2},
    ]

    sorted_products = sort_products(products, "price", descending=True)

    assert sorted_products[0]["name"] == "Laptop"
    assert sorted_products[1]["name"] == "Mouse"


def test_sort_products_rejects_invalid_key():
    products = [{"name": "Mouse", "price": 100, "quantity": 10}]

    with pytest.raises(ValueError):
        sort_products(products, "color")