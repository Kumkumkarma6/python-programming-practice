'''
48. Inventory Management System

Features:

stock
suppliers
billing


'''
class Product:
    def __init__(self, product_id, name, price, quantity):
        self.__product_id=product_id
        self.__name=name
        self.__price=price
        self.__quantity=quantity

    def get_price(self):
        return self.__price
    
    def get_stock(self):
        return self.__quantity

    def update_stock(self, quantity):
        new_stock = self.__quantity + quantity

        if new_stock < 0:
           print("Insufficient stock")
        else:
          self.__quantity=new_stock
        return True
    def __str__(self):
        return f"product id: {self.__product_id} \n product name :{self.__name} \n price : {self.__price}"
class Suppliers:
    def __init__(self, id, name, contact):
        self.__suppliers_id=id
        self.__suppliers_name=name
        self.__contact=contact
    def __str__(self):
        return f"suppliers_id : {self.__suppliers_id} \n suppliers name :{self.__suppliers_name} \n contact no .{self.__contact}"
    def supply_product(self, product, quantity):
        if quantity <= 0:
          print("Enter valid quantity")
          return
        product.update_stock(quantity)
        print(f"{quantity} units supplied successfully")

class Billing:
    def generate_bill(self, product, quantity):
        if quantity <= 0:
            print("Enter valid quantity")
            return
        available_stock = product.get_stock()
        if quantity > available_stock:
            print("Insufficient stock")
            return
        total_amount = product.get_price() * quantity
        product.update_stock(-quantity)
        print("------ CUSTOMER BILL ------")
        print(product)
        print(f"Quantity purchased : {quantity}")
        print(f"Total amount      : ₹{total_amount}")
        print(f"Remaining stock   : {product.get_stock()}")

p1 = Product(101, "Laptop", 50000, 10)
p2 = Product(102, "Mouse", 500, 20)

s1 = Suppliers(1,"Rahul Traders",9876543210)
bill = Billing()

print(p1)
print(p2)
print(s1)

s1.supply_product(p1, 5)
print("Available stock:", p1.get_stock())

bill.generate_bill(p1, 3)
print("Final stock:", p1.get_stock())

        

    
        