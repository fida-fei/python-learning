class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=""):
        self.ledger.append({
            "amount": amount,
            "description": description
        })

    def get_balance(self):
        return sum(item["amount"] for item in self.ledger)

    def check_funds(self, amount):
        if amount > self.get_balance():
            return False
        return True

    def withdraw(self, amount, description=""):
        if self.check_funds(amount):
            self.ledger.append({
                "amount": -amount,
                "description": description
            })
            return True
        return False

    def transfer(self, amount, category):
        if self.check_funds(amount):
            self.withdraw(amount, f"Transfer to {category.name}")
            category.deposit(amount, f"Transfer from {self.name}")
            return True
        return False

    def __str__(self):
        output = self.name.center(30, "*")

        for item in self.ledger:
            description = item["description"][:23]
            amount = item["amount"]

            output += "\n" + f"{description:<23}{amount:>7.2f}"

        output += "\nTotal: " + str(self.get_balance())

        return output


def create_spend_chart(categories):
    spending = []

    for category in categories:
        total = 0

        for item in category.ledger:
            if item["amount"] < 0:
                total += abs(item["amount"])

        spending.append(total)

    total_spent = sum(spending)

    percentages = []

    for amount in spending:
        if total_spent == 0:
            percentage = 0
        else:
            percentage = int(amount / total_spent * 100)
            percentage = (percentage // 10) * 10

        percentages.append(percentage)

    chart = "Percentage spent by category\n"

    for i in range(100, -1, -10):
        chart += f"{i:3}| "

        for percentage in percentages:
            if percentage >= i:
                chart += "o  "
            else:
                chart += "   "

        chart += "\n"

    chart += "    " + "-" * (len(categories) * 3 + 1)

    max_length = max(len(category.name) for category in categories)

    for i in range(max_length):
        chart += "\n     "

        for category in categories:
            if i < len(category.name):
                chart += category.name[i] + "  "
            else:
                chart += "   "

    return chart
