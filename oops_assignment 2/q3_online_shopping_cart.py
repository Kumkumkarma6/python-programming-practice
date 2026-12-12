'''

Online Shopping Cart
Problem

Create a shopping cart system.

Requirements

A cart should:

store customer name
maintain list of products
maintain total bill
Functionalities
Add product
Remove product
Calculate final amount
Apply discount using static method
Track total carts created
Concepts Practiced
list inside object
object interaction
static method
class variable

'''
class ShoppingCart:
    __count=0
    def __init__(self,name,products):
        ShoppingCart.__count+=1
        self.__name=name
        self.__products=products
    @classmethod
    def get_count(cls):
        return cls.__count
    def add_product(self):
        product=input("enter product tou want to add")
        price=int(input("enter price of your product"))
        quantity = int(input("Enter product quantity: "))
        self.__products[product]={"price":price,"quantity":quantity}
        print("your product added")
    def remove_product(self):
        product=input("enter product tou want to remove")
        if product in self.__products:
            self.__products.pop(product)
            print("your product removed")
        else:
            print("product not exist")
    def calculate_bill(self):
        total_bill=0
        for k,v in self.__products.items():
            price=v["price"]
            quantity=v["quantity"]
            total_bill+=price*quantity
        return total_bill
    
    @staticmethod
    def discount(amount,percent):
        return amount - (amount * percent / 100)

    def display(self):
        print("---your cart---")
        print(f"customer name : {self.__name}")
        print(f"products avialable in cart : {self.__products}")

c1=ShoppingCart("kumkum",products = {
    "laptop": {"price": 50000, "quantity": 1},
    "mouse": {"price": 1000, "quantity": 2},
    "keyboard": {"price": 1500, "quantity": 3}
    
})
c2=ShoppingCart("riddhi",{})
c3=ShoppingCart("sema",{})
c1.add_product()
c1.remove_product()
bill=c1.calculate_bill()
total_bill=ShoppingCart.discount(bill,10)

print("orignal bill :",{bill})
print(f"total bill : {total_bill}")
c1.display()
print(f"total cart created:{ShoppingCart.get_count()} ")