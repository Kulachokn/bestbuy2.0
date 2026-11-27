"""Module with the Promotion class"""

from abc import ABC, abstractmethod


class Promotion(ABC):
    """Abstract base class for promotions"""

    def __init__(self, name):
        self.name = name

    @abstractmethod
    def apply_promotion(self, product, quantity) -> float:
        """Return the total price for the quantity after the promotion."""


class PercentDiscount(Promotion):
    """Promotion class for percent discount"""

    def __init__(self, name, percent):
        super().__init__(name)
        self.percent = percent

    def apply_promotion(self, product, quantity) -> float:
        """Return the total price for the quantity after the promotion."""
        full_price = product.price * quantity
        price_with_discount = full_price * (1 - self.percent / 100)
        return price_with_discount


class SecondHalfPrice(Promotion):
    """Promotion class for second half price"""

    def apply_promotion(self, product, quantity) -> float:
        """Return the total price where every second item is half price."""
        half_price_items = quantity // 2
        full_price_items = quantity - half_price_items
        return full_price_items * product.price + half_price_items * product.price / 2


class ThirdOneFree(Promotion):
    """Promotion class for third one free"""

    def apply_promotion(self, product, quantity) -> float:
        """Return the total price where every third item is free."""
        free_items = quantity // 3
        paid_items = quantity - free_items
        return paid_items * product.price
