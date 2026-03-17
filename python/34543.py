class SavingsAccount:
    
    # Constructor method to initialize account details
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.balance = balance
        self.interest_rate = self.set_interest_rate()

    # Method to determine interest rate depending on balance
    def set_interest_rate(self):
        if self.balance < 10000:
            return 4
        elif self.balance < 50000:
            return 6
        else:
            return 8

    # Method to calculate Simple Interest
    def calculate_simple_interest(self, time_years):
        P = self.balance
        R = self.interest_rate
        T = time_years
        simple_interest = (P * R * T) / 100
        return simple_interest

    # Method to calculate Compound Interest (compounded monthly)
    def calculate_compound_interest(self, time_years):
        principal = self.balance
        rate = self.interest_rate / 100
        months = time_years * 12

        for month in range(months):
            principal += principal * (rate / 12)

        compound_interest = principal - self.balance
        return compound_interest


# Get input from user
account_number = input("Enter Account Number: ")
balance = float(input("Enter Balance: "))
years = int(input("Enter Number of Years: "))

# Create object
account = SavingsAccount(account_number, balance)

print("\nAccount Number:", account.account_number)
print("Balance:", account.balance)
print("Interest Rate:", account.interest_rate, "%")

# Simple Interest
si = account.calculate_simple_interest(years)
print("Simple Interest:", si)

# Compound Interest
ci = account.calculate_compound_interest(years)
print("Compound Interest:", ci)