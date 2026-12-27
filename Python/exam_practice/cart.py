import random                  # Q6: Random Order ID
import datetime                # Q7: Order Date
import threading               # Q10: Multithreading
import time
import billing_utility         # Q8: Custom utility module


# Q5: Custom Exception for Invalid Quantity
class InvalidProductQuantity(Exception):
    pass


# Q1: Product Class
class Product:
    def __init__(self, p_id, p_name, price, quantity):
        if quantity <= 0:
            raise InvalidProductQuantity("Quantity must be greater than 0!")
        self.p_id = p_id
        self.p_name = p_name
        self.price = price
        self.quantity = quantity
        self.order_id = random.randint(1000, 9999)     # Q6
        self.order_date = datetime.date.today()        # Q7

    def display(self):
        print(f"Order ID: {self.order_id} | Date: {self.order_date}")
        print(f"Product : {self.p_id} - {self.p_name} | Price: {self.price} | Qty: {self.quantity}")


# Q2: ShoppingCart Class
class ShoppingCart:
    def __init__(self):
        self.items = []

    # Q3: Add product
    def add_item(self, product):
        self.items.append(product)
        print(f"Added: {product.p_name}")

    # Q3: Remove product by Product ID
    def remove_item(self, p_id):
        for item in self.items:
            if item.p_id == p_id:
                self.items.remove(item)
                print(f"Removed: {item.p_name}")
                return
        print("Product ID not found.")

    # Q4: Calculate and return total bill
    def calculate_bill(self):
        total = 0
        for item in self.items:
            total += item.price * item.quantity
        return total

    # Q9: Static method to calculate discount
    @staticmethod
    def calculate_discount(total):
        return total * 0.10   # 10% discount

    def show_bill(self):
        print("\n--- FINAL BILL ---")
        for item in self.items:
            item.display()

        subtotal = self.calculate_bill()
        discount = ShoppingCart.calculate_discount(subtotal)
        gst = billing_utility.calculate_gst(subtotal - discount)
        final_total = (subtotal - discount) + gst

        print(f"\nSubtotal      : {subtotal:.2f}")
        print(f"Discount (10%): -{discount:.2f}")
        print(f"GST (18%)     : +{gst:.2f}")
        print(f"Total Payable : {final_total:.2f}")
        billing_utility.thank_you()


# Q10: Thread worker function
def process_bill(cart, bill_name):
    print(f"\n[{bill_name}] Processing bill...")
    time.sleep(2)
    cart.show_bill()
    print(f"[{bill_name}] Completed!")


# --- Main Program (User Input) ---
cart = ShoppingCart()

n = int(input("How many products do you want to add? "))

for i in range(n):
    print(f"\nEnter details for Product {i + 1}:")
    p_id = int(input("Product ID: "))
    p_name = input("Product Name: ")
    price = float(input("Product Price: "))
    qty = int(input("Product Quantity: "))

    # Q5: Handle invalid quantity exception
    try:
        p = Product(p_id, p_name, price, qty)
        cart.add_item(p)
    except InvalidProductQuantity as e:
        print("Error:", e)

# Optional remove (Q3)
choice = input("\nDo you want to remove a product? (y/n): ").lower()
if choice == "y":
    rem_id = int(input("Enter Product ID to remove: "))
    cart.remove_item(rem_id)

# Q10: Process two bills simultaneously using threads
t1 = threading.Thread(target=process_bill, args=(cart, "Bill-1"))
t2 = threading.Thread(target=process_bill, args=(cart, "Bill-2"))

t1.start()
t2.start()

t1.join()
t2.join()