class BankAccount:
    def assign(self, name, acc_number, acc_type, balance):
        self.name = name
        self.acc_number=acc_number
        self.acc_type=acc_type
        self.balance=balance
    def deposit(self, amount):
        self.balance += amount
        print("Amount deposited successfully")
    def withdraw(self,amount):
        if amount<=self.balance:
            self.balance-=amount
            print("Amount withdrawn successfully")
        else:
            print("Insufficient balance")
    def display(self):
        print("\nAccount Details")
        print("Name:", self.name)
        print("Account Number:", self.acc_number)
        print("Account Type:", self.acc_type)
        print("Balance:", self.balance)
b = BankAccount()
b.assign("Anu", 101, "Savings", 5000)
b.deposit(2000)
b.withdraw(1000)
b.display()