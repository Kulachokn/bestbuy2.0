"""Unit tests for the Product class."""

import pytest
from products import Product


def test_create_normal_product():
    """Test that a valid product is created with correct data and is active."""
    product = Product("MacBook Air M2", price=1450, quantity=100)

    assert product.name == "MacBook Air M2"
    assert product.price == 1450
    assert product.get_quantity() == 100
    assert product.is_active() is True


def test_create_product_with_invalid_details():
    """Test that invalid name, price or quantity raises an error."""
    with pytest.raises(ValueError):
        Product("", price=1450, quantity=100)

    with pytest.raises(ValueError):
        Product("MacBook Air M2", price=-10, quantity=100)

    with pytest.raises(ValueError):
        Product("MacBook Air M2", price=1450, quantity=-1)


def test_product_at_zero_quantity():
    """Product becomes inactive at zero quantity ."""
    product = Product("MacBook Air M2", price=1450, quantity=100)

    product.buy(100)
    assert product.is_active() is False


def test_buying_modifies_quantity_and_returns_total():
    """Test that buying reduces the quantity and returns the total price."""
    product = Product("MacBook Air M2", price=1450, quantity=100)

    total = product.buy(10)
    assert product.quantity == 90
    assert total == 14500


def test_buy_more_than_in_stock_raises_exception():
    """Test that buy raises an exception."""
    product = Product("MacBook Air M2", price=1450, quantity=100)

    with pytest.raises(ValueError):
        product.buy(200)
