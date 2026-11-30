class BankAccount:
    # Q1: Constructor (runs automatically when object is created)
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance  # Double underscore (__) makes it private (Encapsulation)

    # Q3: Getter & Setter (to safely read/update private variables)
    def get_balance(self):
        return self.__balance

    def set_balance(self, amount):
        if amount >= 0:
            self.__balance = amount

    # Q4: Core Business Logic (normal if-else math inside a method)
    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance!")

    # Q2: Display Method
    def display(self):
        print("Account Holder:", self.name)
        print("Current Balance:", self.__balance)

name=input("Enter name :")
balance=int(input("Enter Balance:"))
withdraw=int(input("Enter the amount you want to withdraw :"))

# Q2: Object Creation & Calling Methods
acc1 = BankAccount(name,balance)
acc1.withdraw(withdraw)
acc1.display()