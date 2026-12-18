import json


class Finance:
    """Tracks the ranch's income and expenses.
Attributes: ranch_name (str), opening_balance (float): money in the account at the start
transactions (list): every income/expense, stored as a dictionary """

    def __init__(self, ranch_name, opening_balance=0):
        self.ranch_name = ranch_name
        self.opening_balance = self.check_amount(opening_balance, allow_zero=True)
        self.transactions = []

    def check_amount(self, amount, allow_zero=False):
        """Turn the amount into a float, or raise ValueError if it is invalid."""
        try:
            amount = float(amount)
        except (TypeError, ValueError):
            raise ValueError(f"Amount must be a number, got {amount!r}")

        if amount < 0 or (amount == 0 and not allow_zero):
            raise ValueError("Amount must be greater than zero")
        return amount

    def add_income(self, amount, description=""):
        amount = self.check_amount(amount)
        self.transactions.append(
            {"kind": "income", "amount": amount, "description": description}
        )

    def add_expense(self, amount, description=""):
        amount = self.check_amount(amount)
        if amount > self.balance():
            raise ValueError(f"Not enough money: balance is {self.balance()}")
        self.transactions.append(
            {"kind": "expense", "amount": amount, "description": description}
        )

    def total_income(self):
        return sum(t["amount"] for t in self.transactions if t["kind"] == "income")

    def total_expenses(self):
        return sum(t["amount"] for t in self.transactions if t["kind"] == "expense")

    def balance(self):
        return self.opening_balance + self.total_income() - self.total_expenses()

    def profit(self):
        """Income minus expenses (ignores the opening balance)."""
        return self.total_income() - self.total_expenses()

    def save(self, filename):
        """Save the transactions to a JSON file."""
        data = {
            "ranch_name": self.ranch_name,
            "opening_balance": self.opening_balance,
            "transactions": self.transactions,
        }
        try:
            with open(filename, "w") as file:
                json.dump(data, file, indent=2)
        except OSError as error:
            print(f"Could not save file: {error}")

    @classmethod
    def load(cls, filename):
        """Load a Finance object from a JSON file, or return None if it fails."""
        try:
            with open(filename) as file:
                data = json.load(file)
            finance = cls(data["ranch_name"], data["opening_balance"])
            finance.transactions = data["transactions"]
            return finance
        except FileNotFoundError:
            print(f"File {filename!r} does not exist")
        except json.JSONDecodeError:
            print(f"File {filename!r} is not valid JSON")
        except KeyError as error:
            print(f"File {filename!r} is missing the field {error}")
        return None

    def __repr__(self):
        return f"Finance({self.ranch_name!r}, balance={self.balance()})"


# Usage
if __name__ == "__main__":
    finance = Finance("Green Valley Ranch", opening_balance=5000)
    finance.add_expense(800, "Winter hay")
    finance.add_income(3575, "Sold cow C-001")
    print(finance)   # Finance('Green Valley Ranch', balance=7775.0)

    # Handling errors with try/except
    try:
        finance.add_income("abc")
    except ValueError as error:
        print("Error:", error)

    try:
        finance.add_expense(999999, "New tractor")
    except ValueError as error:
        print("Error:", error)

    finance.save("finance.json")
    loaded = Finance.load("finance.json")
    print(loaded)