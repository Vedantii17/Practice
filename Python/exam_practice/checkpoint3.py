class Vehicle:
    def __init__(self,brand,speed):
       self.brand=brand
       self.__speed=speed
    
    def getSpeed(self):
        return self.__speed
    
    def setSpeed(self,s):
        self.__speed=s
    
    def display(self):
        print("Brand Name :",self.brand)
        print("Speed :",self.__speed)

class ElectricVehicle(Vehicle):
    def __init__(self, brand,battery,speed):
        super().__init__(brand,speed)
        self.battery=battery
    def display(self):
        print("Brand Name :",self.brand)
        print("Speed :",self.getSpeed())
        print("Battery:",self.battery)

brand=input("Enter Brand Name:")
speed=int(input("Enter Vehicle speed:"))
battery=int(input("Enter Battery:"))

v=Vehicle(brand,speed)
e=ElectricVehicle("Tata",12000,70)
v.setSpeed(speed) 
e.display()   