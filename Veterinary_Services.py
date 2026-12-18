from datetime import date, timedelta


class Veterinary_Service:
    """A simple vet clinic that records visits for animals.
Attributes: name (str): name of the clinic, visits (list): every visit, stored as a dictionary """

    FEES = {
        "checkup": 40,
        "vaccination": 25,
        "treatment": 80,
        "surgery": 400,
    }

    VACCINATION_INTERVAL_DAYS = 365

    def __init__(self, name):
        self.name = name
        self.visits = []

    def add_visit(self, animal, visit_type, notes="", extra_cost=0, visit_date=None):
        """Record a visit and return it."""
        if visit_type not in self.FEES:
            raise ValueError(f"Unknown visit type: {visit_type!r}")
        if extra_cost < 0:
            raise ValueError("Extra cost cannot be negative")

        visit = {
            "tag_id": animal.tag_id,
            "type": visit_type,
            "date": visit_date or date.today(),
            "notes": notes,
            "cost": self.FEES[visit_type] + extra_cost,
        }
        self.visits.append(visit)
        return visit

    def history(self, animal):
        """All visits for one animal."""
        return [v for v in self.visits if v["tag_id"] == animal.tag_id]

    def last_visit(self, animal):
        """The most recent visit for an animal, or None."""
        visits = self.history(animal)
        if not visits:
            return None
        return max(visits, key=lambda v: v["date"])

    def total_cost(self, animal):
        """Total vet spending on one animal."""
        return sum(v["cost"] for v in self.history(animal))

    def vaccination_due(self, animal):
        """True if the animal was never vaccinated or the last shot is over a year old."""
        shots = [v["date"] for v in self.history(animal) if v["type"] == "vaccination"]
        if not shots:
            return True
        return date.today() > max(shots) + timedelta(days=self.VACCINATION_INTERVAL_DAYS)

    def __repr__(self):
        return f"Veterinary_Service({self.name!r}, visits={len(self.visits)})"


# Usage
if __name__ == "__main__":
    from Livestock import Livestock

    cow = Livestock("cattle", "C-001", 550, "black", "Angus",
                    date(2022, 3, 15), "female", "beef", 1800)

    vet = Veterinary_Service("Green Valley Clinic")
    vet.add_visit(cow, "vaccination", "Annual shot", visit_date=date(2025, 1, 10))
    vet.add_visit(cow, "treatment", "Hoof infection", extra_cost=30)

    print(vet.history(cow))
    print("Last visit:", vet.last_visit(cow)["type"])
    print("Total cost:", vet.total_cost(cow))
    print("Vaccination due:", vet.vaccination_due(cow))