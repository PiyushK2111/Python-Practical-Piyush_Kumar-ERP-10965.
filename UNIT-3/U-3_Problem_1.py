# Piyush_Kumar_10965_Unit:3_3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 5.0
    def __init__(self, acc_no, name, balance):
        self._account_number = acc_no  # Protected
        self.name = name
        self.__balance = balance       # Private
        self.history = []
        BankAccount.total_accounts += 1
        self.history.append("Account created")
    
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append("Deposited: " + str(amount))
            print("Deposit successful!")
        else:
            print("Invalid amount!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount!")
        elif amount <= self.__balance:
            self.__balance -= amount
            self.history.append("Withdrawn: " + str(amount))
            print("Withdrawal successful!")
        else:
            print("Insufficient balance! Overdraft not allowed.")

    def transfer(self, receiver, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            receiver.__balance += amount
            self.history.append("Transferred: " + str(amount))
            receiver.history.append("Received: " + str(amount))
            print("Transfer successful!")
        else:
            print("Invalid amount or insufficient balance!")
    
    def get_balance(self):
        return self.__balance

    def show_history(self):
        print("\nTransaction History:")
        for item in self.history:
            print(item)

    @classmethod
    def update_interest(cls, rate):
        if rate >= 0:
            cls.interest_rate = rate
            print("Interest rate updated!")
        else:
            print("Invalid interest rate!")

    @staticmethod
    def validate_account(acc_no):
        return acc_no.isdigit() and len(acc_no) == 6

accounts = {}
while True:
    print("\n===== BANKING SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Check Balance")
    print("6. Transaction History")
    print("7. Update Interest Rate")
    print("8. Total Accounts")
    print("9. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        acc_no = input("Enter 6-digit account number: ")
        if not BankAccount.validate_account(acc_no):
            print("Invalid account number!")
        elif acc_no in accounts:
            print("Account already exists!")
        else:
            name = input("Enter account holder name: ")
            balance = float(input("Enter initial balance: "))
            if balance < 0:
                print("Invalid balance!")
            else:
                accounts[acc_no] = BankAccount(acc_no, name, balance)
                print("Account created successfully!")
    elif choice == "2":
        acc_no = input("Enter account number: ")
        if acc_no in accounts:
            amount = float(input("Enter deposit amount: "))
            accounts[acc_no].deposit(amount)
        else:
            print("Account not found!")
    elif choice == "3":
        acc_no = input("Enter account number: ")
        if acc_no in accounts:
            amount = float(input("Enter withdrawal amount: "))
            accounts[acc_no].withdraw(amount)
        else:
            print("Account not found!")
    elif choice == "4":
        sender = input("Enter sender account: ")
        receiver = input("Enter receiver account: ")
        if sender in accounts and receiver in accounts:
            amount = float(input("Enter transfer amount: "))
            accounts[sender].transfer(accounts[receiver], amount)
        else:
            print("Account not found!")
    elif choice == "5":
        acc_no = input("Enter account number: ")
        if acc_no in accounts:
            print("Balance:", accounts[acc_no].get_balance())
        else:
            print("Account not found!")
    elif choice == "6":
        acc_no = input("Enter account number: ")
        if acc_no in accounts:
            accounts[acc_no].show_history()
        else:
            print("Account not found!")
    elif choice == "7":
        rate = float(input("Enter new interest rate: "))
        BankAccount.update_interest(rate)
    elif choice == "8":
        print("Total Accounts:", BankAccount.total_accounts)
        print("Interest Rate:", BankAccount.interest_rate, "%")
    elif choice == "9":
        print("Thank you for using our bank!")
        break
    else:
        print("Invalid choice!")
