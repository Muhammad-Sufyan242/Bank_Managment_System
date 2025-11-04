class Bank:
    def __init__(self):
        self.deposit = 0
        self.withdraw = 0
        self.balance = 0

    def details(self):
        print(f"\nDeposit amount is {self.deposit} RS")
        print(f"Withdraw amount is {self.withdraw} RS")
        print(f"Balance amount is {self.balance} RS\n")

    def balance_check(self):
        if self.balance < 0:
            print("Your account is overdrawn!")
        elif self.balance > 0:
            print(f"Your current balance is {self.balance} RS.")
        else:
            print("Your account is empty.")

    def deposit_amount(self):
        deposit = int(input("Enter deposit amount: "))
        self.deposit += deposit
        self.balance += deposit
        print(f"You deposited {deposit} RS.")
        self.balance_check()

    def withdraw_amount(self):
        withdraw = int(input("Enter withdraw amount: "))
        if withdraw > self.balance:
            print("Insufficient balance!")
        else:
            self.withdraw += withdraw
            self.balance -= withdraw
            print(f"You withdrew {withdraw} RS.")
            self.balance_check()


# --- Object creation and function calls ---
account = Bank()
account.deposit_amount()
account.withdraw_amount()
account.details()
account.balance_check()
