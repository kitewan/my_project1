from datetime import date

from Livestock import Livestock
from Customers import Customer
from Veterinary_Services import Veterinary_Service
from Food import Food
from Finance import Finance


def main():
    ranch = Finance("Green Valley Ranch", opening_balance=5000)
    vet = Veterinary_Service("Green Valley Clinic")

    # Animals
    cow = Livestock("cattle", "C-001", 550, "black", "Angus",
                    date(2022, 3, 15), "female", "beef", 1800)
    pig = Livestock("pig", "P-001", 120, "pink", "Duroc",
                    date(2024, 6, 1), "male", "meat", 200)

    # Feed
    hay = Food("hay", ["cattle", "sheep", "horse", "goat"], 0.20, stock_kg=500)

    # Feeding costs the ranch money
    try:
        ranch.add_expense(hay.feed(cow, 12), "Hay for C-001")
        ranch.add_expense(hay.feed(pig, 5), "Hay for P-001")   # pigs can't eat hay
    except ValueError as error:
        print("Feeding problem:", error)

    # Vet visit
    visit = vet.add_visit(cow, "checkup", "Routine check")
    ranch.add_expense(visit["cost"], "Vet: checkup for C-001")

    # Sale to a customer
    customer = Customer("CU-001", "Anna Meyer", "0211-555-0100",
                        "anna@example.com", "butcher")
    customer.buy_animal(cow)
    payment = 1000
    customer.make_payment(payment)
    ranch.add_income(payment, f"Payment from {customer.name}")

    # Report
    print("--- Ranch report ---")
    print(ranch)
    print("Income:  ", ranch.total_income())
    print("Expenses:", ranch.total_expenses())
    print("Profit:  ", ranch.profit())
    print(customer.summary())
    print(hay, "| low stock:", hay.is_low())
    print("Vaccination due for C-001:", vet.vaccination_due(cow))


if __name__ == "__main__":
    main()