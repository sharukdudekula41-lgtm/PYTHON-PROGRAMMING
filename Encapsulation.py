class BankAccount:

    def _init_(self, balance):
       self._balance = balance

    def deposit(self, amount):
        self._balance += amount

    def show_balance(self):
        print(self._balance)

    account = BankAccount(10000)

    account.deposit(50000)
    account.show_balance()