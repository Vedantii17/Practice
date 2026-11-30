import threading
import time


class Product:
    def __init__(self, pid, pname):
        self.pid = pid
        self.pname = pname
        self.__price = 0

    def getprice(self):
        return self.__price

    def setprice(self, p):
        if p <= 0:  # 1. Check 'p', not 'self.__price'
            raise ValueError("Invalid Price")
        else:
            self.__price = p

    def display(self):
        print("Product id :", self.pid)
        print("Product name :", self.pname)
        print("Product price :", self.__price)

    def discount(self):
        dp = self.__price * 0.9
        print("Discounted Price:", dp)


class Cart:
    def __init__(self):
        self.items = []

    def additems(self, i):
        self.items.append(i)

    def displayitem(self):
        for i in self.items:
            i.display()


class ElectronicProduct(Product):
    # 3. No __init__ needed—inherits Product's __init__(pid, pname) automatically!
    def discount(self):
        dpe = self.getprice() * 0.8  # 4. Use getprice() for private variables
        print("Discounted price for electronic item:", dpe)


# 5. Thread function
def checkout(cart):
    print("Checking your items in cart...")
    time.sleep(2)
    cart.displayitem()


# --- Main Code ---
c = Cart()

# 2. Wrap risky input/setter in try-except
try:
    p = Product(1, "Chocolate")
    p.setprice(100)
    p.discount()
    c.additems(p)

    e = ElectronicProduct(2, "Headphones")
    e.setprice(2000)
    e.discount()
    c.additems(e)

    # 5. Start and join thread at the bottom
    t = threading.Thread(target=checkout, args=(c,))
    t.start()
    t.join()

except ValueError as err:
    print("Error:", err)