import random
import threading
import time
import interest  # Q8


class Account:
    def __init__(self, accno, holder):
        self.accno = accno
        self.holder = holder
        self.__balance = 0
        self.pin = random.randint(1000, 9999)  # Q7

    def displayinfo(self):
        print("Account no:", self.accno)
        print("Account holder:", self.holder)
        print("Account balance:", self.__balance)
        print("PIN:", self.pin)

    def getbal(self):
        return self.__balance

    def setbal(self, amount):
        if amount < 0:
            raise ValueError("Invalid amount")
        else:
            self.__balance = amount

    def deposite(self, amt):  # Q4
        self.__balance += amt


class SavingsAccount(Account):  # Q9
    def displayinfo(self):
        print("Account Type: Savings")
        super().displayinfo()


class Bank:  # Q5
    def __init__(self):
        self.accounts = []

    def add_account(self, acc):
        self.accounts.append(acc)

    def show_all(self):
        for acc in self.accounts:
            acc.displayinfo()


def audit(bank):  # Q10
    time.sleep(1)
    bank.show_all()


# --- Main Code ---
accno = int(input("Enter account no:"))
holder = input("Enter holder:")
amt = float(input("Enter Balance :"))

a = SavingsAccount(accno, holder)
try:
    a.setbal(amt)
    a.deposite(500)
    print("Interest:", interest.calc_interest(a.getbal()))
except ValueError as e:
    print(e)

b = Bank()
b.add_account(a)

t = threading.Thread(target=audit, args=(b,))
t.start()
t.join()