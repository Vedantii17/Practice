# Q1. Create a FoodItem class with item_id, item_name, and price, initialized via a constructor using user input. 
# Q2. Create an Order class to manage a list of FoodItem objects (and hold order details). 

class InvalidQantityError(Exception):
    pass

class FoodItem:
    def __init__(self,item_id,item_name,price,quantity):
        self.item_id=item_id
        self.item_name=item_name
        self.price=price
        self.quantity=quantity
    def display(self):
        print("Your Product Id:",self.item_id)
        print("Your Product Name:",self.item_name)
        print("Your Product Price:",self.price)

class Order:
    def __init__(self):
        self.items=[]
# Q3. Implement methods inside Order to add and remove food items from the order.
    def add_item(self,product):
        self.items.append(product)
    def remove_item(self,id):
        for item in self.items:
            if item.item_id==id:
               self.items.remove(item)
               print("Removed Item:",item.item_name)
               return
        print("Item not found")
    def display(self):
        for i in self.items:
            i.display()
# Q4. Calculate and display the total bill for all food items in the order.
    def calculate_bill(self):
        total=0
        for item in self.items:
            total=item.price+total
        print("Total Bill:",total)
o=Order()

n=int(input("Please tell me number of Food items you want to add:"))
for i in range(n):
    print("Product Info",i+1)
    id=int(input("Enter Item id:"))
    name=input("Enter Item Name:")
    price=float(input("Enter Item Price:"))
    quantity=int(input("Enter no of quantity:"))

    try:
        if quantity <= 0:
            raise InvalidQantityError("Please enter a valid quantity")

        f = FoodItem(id, name, price, quantity)
        o.add_item(f)

    except InvalidQantityError as e:
        print("Error:", e)

choice=input("Do you want to remove any item(y/n):")
if choice=="y":
    remove=int(input("Enter Item you want to remove:"))

o.remove_item(remove)
print("Order Details:")
o.display()
o.calculate_bill()