# class InvalidAge(Exception):
#     pass
# class Voter:
#     def __init__(self,name):
#         self.name=name
#         self.__age=0
#     def getAge(self):
#         return self.__age
#     def setAge(self,a):
#         if a<=18:
#             raise InvalidAge("You are not eligible for voting")
#         else:
#             self.__age=a
#     def displayinfo(self):
#         print("Voter's Name:",self.name)
#         print("Voter's Age",self.__age)

# name=input("Enter Name:")
# age=int(input("Enter Age:"))

# v=Voter(name)
# try:
#     v.getAge(age)
# except InvalidAge as e:
#     print(e)
# v.displayinfo()

class InsufficientBalance(Exception):
    pass

class Wallet:
    def __init__(self,owner):
        self.owner=owner
        self.__balance=1000
    def getBalance(self):
        return self.__balance
    def withdraw(self,amount):
        if amount>=self.__balance:
            raise InsufficientBalance("balance is Insufficient")
        else:
            self.__balance-=amount
            print("Available Balance:",self.__balance)

owner=input("Enter Name:")
amt=int(input("Enter the amount you want to withdraw:"))

w=Wallet(owner)
try:
    w.getBalance()
    w.withdraw(amt)
except InsufficientBalance as e:
    print(e)
