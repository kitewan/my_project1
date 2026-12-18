class Food:
    """A type of feed kept in stock on the ranch.
Attributes: name (str): e.g. "hay", "corn", eaten_by (list): animals that can eat it, e.g. ["cattle", "sheep"],cost_per_kg (float),
stock_kg (float): amount currently in storage """

    def __init__(self, name, eaten_by, cost_per_kg, stock_kg=0):
        if cost_per_kg < 0 or stock_kg < 0:
            raise ValueError("Cost and stock cannot be negative")

        self.name = name
        self.eaten_by = eaten_by
        self.cost_per_kg = cost_per_kg
        self.stock_kg = stock_kg

    def add_stock(self, kg):
        """Add newly bought feed to storage."""
        if kg <= 0:
            raise ValueError("Amount must be greater than zero")
        self.stock_kg += kg

    def feed(self, livestock, kg):
        """Feed an animal and return the cost of the food used."""
        if livestock.animal not in self.eaten_by:
            raise ValueError(f"{livestock.animal} cannot eat {self.name}")
        if kg <= 0:
            raise ValueError("Amount must be greater than zero")
        if kg > self.stock_kg:
            raise ValueError(f"Not enough {self.name}: only {self.stock_kg} kg left")

        self.stock_kg -= kg
        return round(kg * self.cost_per_kg, 2)

    def is_low(self, limit_kg=100):
        """True if the stock has dropped below the limit."""
        return self.stock_kg < limit_kg

    def __repr__(self):
        return f"Food({self.name!r}, stock={self.stock_kg}kg)"


# Usage
if __name__ == "__main__":
    from datetime import date
    from Livestock import Livestock

    cow = Livestock("cattle", "C-001", 550, "black", "Angus",
                    date(2022, 3, 15), "female", "beef", 1800)

    hay = Food("hay", ["cattle", "sheep", "horse", "goat"], 0.20, stock_kg=500)

    cost = hay.feed(cow, 12)
    print(cost)    # 2.4
    print(hay)     # Food('hay', stock=488kg)

    try:
        hay.feed(cow, 1000)
    except ValueError as error:
        print("Error:", error)

    print("Low stock:", hay.is_low())