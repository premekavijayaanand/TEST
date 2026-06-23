class Account:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance =  self.balance +  amount
        print("Deposited:", amount)
        print("Balance:", self.balance)

    def withdraw(self, amount):
        if amount> self.balance:
            print("Insufficient balance")
        else:
            self.balance = self.balance - amount
            print("Withdrawn:", amount)
            print("Balance:", self.balance)
    def check_balance(self):
        print("Balance:", self.balance)

        acc = Account("John", 1000)
        acc.deposit(500)
        acc.withdraw(200)
        acc.check_balance()