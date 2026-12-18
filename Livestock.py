from datetime import date


class Livestock:
    """A livestock animal with identification, breed info and valuation.
Attributes: animal (str): species, e.g. "cattle", "sheep",tag_id (str): unique identifier, weight (float): weight in kg,
color (str), breed (str), birth_date (date), sex (str): "male" or "female", purpose (str): e.g. "beef", "dairy", "wool",
 purchase_price (float): what the ranch paid for the animal """

    # species -> purpose -> breeds
    BREEDS = {
        "cattle": {
            "beef": ["Angus", "Hereford", "Charolais"],
            "dairy": ["Holstein", "Jersey"],
        },
        "sheep": {
            "meat": ["Suffolk"],
            "wool": ["Merino"],
        },
        "horse": {
            "working": ["Quarter Horse"],
            "riding": ["Arabian", "Thoroughbred", "Frisian"],
        },
        "goat": {
            "meat": ["Boer"],
            "dairy": ["Saanen", "Nubian"],
        },
        "pig": {
            "meat": ["Duroc", "Yorkshire", "Berkshire"],
        },
    }

    PRICE_PER_KG = {
        "cattle": 6.50,
        "sheep": 3.00,
        "goat": 3.50,
        "pig": 2.00,
    }

    VALID_SEXES = {"male", "female"}

    def __init__(self, animal, tag_id, weight, color, breed,
                 birth_date, sex, purpose, purchase_price):
        animal = animal.strip().lower()
        purpose = purpose.strip().lower()

        if animal not in self.BREEDS:
            raise ValueError(f"Unknown animal: {animal!r}")
        if purpose not in self.BREEDS[animal]:
            raise ValueError(f"{animal} has no purpose {purpose!r}")

        # Match the breed ignoring upper/lower case
        matched_breed = next(
            (b for b in self.BREEDS[animal][purpose]
             if b.lower() == breed.strip().lower()),
            None,
        )
        if matched_breed is None:
            raise ValueError("Invalid breed for this animal and purpose")

        if not tag_id:
            raise ValueError("Tag ID cannot be empty")
        if weight <= 0:
            raise ValueError("Weight must be positive")
        if sex.strip().lower() not in self.VALID_SEXES:
            raise ValueError(f"Sex must be one of {self.VALID_SEXES}")
        if purchase_price < 0:
            raise ValueError("Purchase price cannot be negative")
        if birth_date > date.today():
            raise ValueError("Birth date cannot be in the future")

        self.animal = animal
        self.tag_id = tag_id
        self.weight = weight
        self.color = color
        self.breed = matched_breed
        self.birth_date = birth_date
        self.sex = sex.strip().lower()
        self.purpose = purpose
        self.purchase_price = purchase_price

    @property
    def age(self):
        """Age in whole years."""
        today = date.today()
        years = today.year - self.birth_date.year
        if (today.month, today.day) < (self.birth_date.month, self.birth_date.day):
            years -= 1
        return years

    @property
    def market_value(self):
        """Estimated value based on weight. Horses aren't priced per kg."""
        if self.animal not in self.PRICE_PER_KG:
            raise NotImplementedError(
                f"No per-kg pricing for {self.animal}; set a price manually"
            )
        return round(self.weight * self.PRICE_PER_KG[self.animal], 2)

    @property
    def profit(self):
        """Expected profit if sold at market value."""
        return self.market_value - self.purchase_price

    def update_weight(self, new_weight):
        """Record a new weight after weighing the animal."""
        if new_weight <= 0:
            raise ValueError("Weight must be positive")
        self.weight = new_weight

    def __repr__(self):
        return (f"Livestock({self.animal!r}, tag={self.tag_id!r}, "
                f"breed={self.breed!r}, weight={self.weight}kg)")


# Usage
if __name__ == "__main__":
    cow = Livestock("cattle", "C-001", 550, "black", "Angus",
                    date(2022, 3, 15), "female", "beef", 1800)

    print(cow)               # Livestock('cattle', tag='C-001', breed='Angus', weight=550kg)
    print(cow.age)
    print(cow.purpose)       # beef
    print(cow.market_value)  # 3575.0
    print(cow.profit)        # 1775.0

    try:
        Livestock("cattle", "C-002", 500, "brown", "Jersey",
                  date(2021, 5, 1), "female", "beef", 1500)   # Jersey is dairy
    except ValueError as error:
        print("Error:", error)








