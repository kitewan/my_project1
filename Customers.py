from datetime import date


class Customer:
    """A customer who buys livestock from the ranch.
Attributes: customer_id (str): unique identifier, name (str), phone (str), email (str), customer_type (str): "individual", "farm", "butcher" or "dealer",
purchases (list): every animal bought, stored as a dictionary, balance (float): amount the customer still owes the ranch """

    CUSTOMER_TYPES = ("individual", "farm", "butcher", "dealer")

    def __init__(self, customer_id, name, phone, email="", customer_type="individual"):
        if not name:
            raise ValueError("Name cannot be empty")
        if customer_type not in self.CUSTOMER_TYPES:
            raise ValueError(f"Customer type must be one of {self.CUSTOMER_TYPES}")

        self.customer_id = customer_id
        self.name = name
        self.phone = phone
        self.email = email
        self.customer_type = customer_type
        self.purchases = []
        self.balance = 0.0

    def buy_animal(self, livestock, price=None, purchase_date=None):
        """Record the purchase of a Livestock animal.

        Defaults to the animal's market value if no price is given.
        """
        if price is None:
            price = livestock.market_value
        if price < 0:
            raise ValueError("Price cannot be negative")
        if any(p["tag_id"] == livestock.tag_id for p in self.purchases):
            raise ValueError(f"{livestock.tag_id!r} was already bought by {self.name}")

        purchase = {
            "tag_id": livestock.tag_id,
            "animal": livestock.animal,
            "breed": livestock.breed,
            "purpose": livestock.purpose,
            "price": price,
            "profit": price - livestock.purchase_price,  # ranch's profit on this sale
            "date": purchase_date or date.today(),
        }
        self.purchases.append(purchase)
        self.balance += price
        return purchase

    def make_payment(self, amount):
        """Record a payment from the customer."""
        if amount <= 0:
            raise ValueError("Payment must be positive")
        if amount > self.balance:
            raise ValueError(f"Payment exceeds the balance of {self.balance}")
        self.balance -= amount

    def total_spent(self):
        """Total value of everything the customer has bought."""
        return sum(p["price"] for p in self.purchases)

    def purchases_of(self, animal):
        """All purchases of one kind of animal, e.g. 'cattle'."""
        return [p for p in self.purchases if p["animal"] == animal]

    def summary(self):
        """A short text summary of the customer's account."""
        return (f"{self.name} ({self.customer_type}): "
                f"{len(self.purchases)} animals bought, "
                f"spent {self.total_spent()}, owes {self.balance}")

    def __repr__(self):
        return (f"Customer({self.customer_id!r}, {self.name!r}, "
                f"{self.customer_type}, balance={self.balance})")


# Usage
if __name__ == "__main__":
    from Livestock import Livestock

    cow = Livestock("cattle", "C-001", 550, "black", "Angus",
                    date(2022, 3, 15), "female", "beef", 1800)
    pig = Livestock("pig", "P-001", 120, "pink", "Duroc",
                    date(2024, 6, 1), "male", "meat", 200)

    customer = Customer("CU-001", "Anna Meyer", "0211-555-0100",
                        "anna@example.com", "butcher")

    customer.buy_animal(cow)               # priced at market value: 3575.0
    customer.buy_animal(pig, price=250)    # negotiated price
    customer.make_payment(1000)

    print(customer)                        # ... balance=2825.0
    print(customer.summary())
    print(customer.purchases_of("cattle"))