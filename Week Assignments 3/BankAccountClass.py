class BankAccount:
    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposited:", amount)
        else:
            print("Invalid deposit amount!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount!")
        elif amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
            print("Withdrawn:", amount)

    def display_balance(self):
        print("\n--------DISPLAYING BALANCE----------")
        print("Account Holder:", self.account_holder)
        print("Current Balance:", self.balance)
        print("------------------------------------")


# Main Program
name = input("Enter account holder name -> ")
initial_balance = float(input("Enter initial balance -> "))

account = BankAccount(name, initial_balance)

while True:
    print("\n--- Bank Menu ---")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Display Balance")
    print("4. Exit")

    choice = input("\nEnter your choice -> ")

    if choice == "1":
        amount = float(input("Enter amount to deposit -> "))
        account.deposit(amount)

    elif choice == "2":
        amount = float(input("Enter amount to withdraw -> "))
        account.withdraw(amount)

    elif choice == "3":
        account.display_balance()

    elif choice == "4":
        print("Thank you for using the bank system!")
        break

    else:
        print("Invalid choice! Please try again.")