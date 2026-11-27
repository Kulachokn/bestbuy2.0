"""Module with the Product class"""


class Product:
    """Class representing a product"""

    def __init__(self, name, price, quantity):
        """Constructor method"""
        if name.strip() == "":
            raise ValueError("Enter the product name")
        self.name = name
        if price < 0:
            raise ValueError("Price cannot be negative")
        self.price = float(price)
        if quantity < 0:
            raise ValueError("Quantity cannot be negative")
        self.quantity = quantity
        self.active = True
        self.promotion = None

    def get_quantity(self) -> int:
        """Method that returns the quantity of the product."""
        return self.quantity

    def set_quantity(self, quantity):
        """Method that sets the quantity of the product."""
        if quantity < 0:
            raise ValueError("Quantity cannot be negative")
        self.quantity = quantity
        if self.quantity == 0:
            self.deactivate()

    def is_active(self) -> bool:
        """Method that checks if the product is active."""
        return self.active

    def activate(self):
        """Method that activates the product."""
        self.active = True

    def deactivate(self):
        """Method that deactivates the product."""
        self.active = False

    def show(self):
        """Method that returns the product details."""
        details = f"{self.name}, Price: {self.price}, Quantity: {self.quantity}"
        if self.promotion is not None:
            details += f", Promotion: {self.promotion.name}"
        return details

    def buy(self, quantity) -> float:
        """Method that buys the product"""
        if quantity < 1:
            raise ValueError("Quantity cannot be less than one")
        if quantity > self.quantity:
            raise ValueError(f"Purchase is not possible; "
                             f"there are only {self.quantity} items in stock.")

        if self.promotion is not None:
            total = self.promotion.apply_promotion(self, quantity)
        else:
            total = quantity * self.price

        self.set_quantity(self.quantity - quantity)
        return total

    def get_promotion(self):
        """Method that returns the product promotion."""
        return self.promotion

    def set_promotion(self, promotion):
        """Method that sets the product promotion."""
        self.promotion = promotion


class NonStockedProduct(Product):
    """Class representing a non-Stocked product"""

    def __init__(self, name, price):
        super().__init__(name, price, quantity=0)

    def show(self):
        """Method that returns the product details."""
        details = f"{self.name}, Price: {self.price}, Quantity: ♾️"
        if self.promotion is not None:
            details += f", Promotion: {self.promotion.name}"
        return details

    def buy(self, quantity) -> float:
        """Method that buys the product"""
        if quantity < 1:
            raise ValueError("Quantity cannot be less than one")

        if self.promotion is not None:
            total = self.promotion.apply_promotion(self, quantity)
        else:
            total = quantity * self.price
        return total


class LimitedProduct(Product):
    """Class representing a Limited Product"""

    def __init__(self, name, price, quantity, maximum):
        super().__init__(name, price, quantity)
        self.maximum = maximum

    def show(self):
        """Method that returns the product details."""
        return f"{super().show()}, Maximum per order: {self.maximum}"

    def buy(self, quantity) -> float:
        """Method that buys the product"""

        if quantity > self.maximum:
            raise ValueError(f"You can buy it only {self.maximum}")

        return super().buy(quantity)


def main():
    """Main method"""


if __name__ == "__main__":
    main()
