class BankAccount:

    def __init__(self, holder, balance):
        self.holder = holder
        self.balance = balance

    def deposit(self,amount):
        self.balance += amount

    def withdraw(self,amount):
        if amount > self.balance:
            print("Insufficient Balance in your bank account ")
        else:
            self.balance -= amount

    def show_balance(self):
        print(self.balance)

bank_acc1 = BankAccount("Raj", 100000)
print(bank_acc1.balance)

bank_acc1.withdraw(20000)
print(bank_acc1.balance)

bank_acc1.deposit(50000)
print(bank_acc1.balance)

bank_acc1.withdraw(140000)
print(bank_acc1.balance)
