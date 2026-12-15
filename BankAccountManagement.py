
class Account:
    bank_name = "SPPU Bank"
    total_accounts = 0

    def __init__(self, acc_no, name, balance):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance
        Account.total_accounts += 1

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposited:", amount)
        else:
            print("Invalid amount")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance")

    def enquiry(self):
        print("Account:", self.acc_no)
        print("Name:", self.name)
        print("Balance:", self.balance)

    @classmethod
    def count(cls):
        return cls.total_accounts

    @staticmethod
    def valid_amount(amount):
        return amount > 0

    def __del__(self):
        print("Account closed:", self.acc_no)


class SavingsAccount(Account):
    def withdraw(self, amount):
        if self.balance - amount >= 500:
            super().withdraw(amount)
        else:
            print("Minimum balance of 500 required")


class CurrentAccount(Account):
    def withdraw(self, amount):
        if amount <= self.balance + 2000:
            self.balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Overdraft limit exceeded")


accounts = {}

while True:
    print("\n1.Create 2.Deposit 3.Withdraw")
    print("4.Balance 5.Close 6.Exit")

    ch = input("Enter choice: ")

    if ch == "1":
        no = input("Account number: ")
        name = input("Name: ")
        balance = float(input("Opening balance: "))
        typ = input("S for Savings, C for Current: ").upper()

        if typ == "S":
            accounts[no] = SavingsAccount(no, name, balance)
        else:
            accounts[no] = CurrentAccount(no, name, balance)

        print("Account created")
        print("Total accounts:", Account.count())

    elif ch in ["2", "3", "4", "5"]:
        no = input("Enter account number: ")

        if no not in accounts:
            print("Account not found")
            continue

        acc = accounts[no]

        if ch == "2":
            acc.deposit(float(input("Amount: ")))

        elif ch == "3":
            acc.withdraw(float(input("Amount: ")))

        elif ch == "4":
            acc.enquiry()

        elif ch == "5":
            del accounts[no]
            Account.total_accounts -= 1
            print("Account closed")

    elif ch == "6":
        print("Thank you")
        break

    else:
        print("Invalid choice")

accounts.clear()
