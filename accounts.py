class Account:
    def __init__(self, name, balance=0):
        self.__account_name = name
        self.set_balance(balance)


    def deposit(self, amount):
        if amount > 0:
            self.set_balance(self.__account_balance + amount)
            return True
        else:
            return False


    def withdraw(self, amount):
        if amount > 0 and self.__account_balance >= amount:
            self.set_balance(self.__account_balance - amount)
            return True
        else:
            return False


    def get_balance(self):
        return self.__account_balance
    

    def get_name(self):
        return self.__account_name


    def set_balance(self, value):
        if value < 0:
            self.__account_balance = 0
        else:
            self.__account_balance = value


    def set_name(self, value):
        self.account_name = value


    def __str__(self):
        return f'Account name = {self.__account_name}, Account balance = {self.__account_balance:.2f}'


class SavingAccount(Account):

    MINIMUM = 100
    RATE = 0.02

    def __init__(self, name):
        super().__init__(name, SavingAccount.MINIMUM)
        self.__deposit_count = 0


    def apply_interest(self):
        self.set_balance(self.get_balance() * (1 + SavingAccount.RATE))


    def deposit(self, amount):
        super().deposit(amount)
        if amount > 0:
            self.__deposit_count += 1
            if self.__deposit_count % 5 == 0:
                self.apply_interest()
            return True
        else:
            return False
        

    def withdraw(self, amount):
        if self.get_balance() - amount < SavingAccount.MINIMUM:
            return False
        else:
            return super().withdraw(amount)


    def set_balance(self, value):
        if value >= SavingAccount.MINIMUM:
            super().set_balance(value)
        else:
            super().set_balance(SavingAccount.MINIMUM)


    def __str__(self):
        return "SAVING ACCOUNT: " + super().__str__()