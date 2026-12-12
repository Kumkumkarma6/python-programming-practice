'''
Product Inventory
Create a class Product with fields: productId, name, quantity, price.
Use setters to assign values. Add a method to calculate total value (quantity * price).
'''
class Product:
    def __init__(self):
        self.__productId=0
        self.__name=""
        self.__quantity=0
        self.__price=0
    def set_pro_id(self,id):
        self.__productId=id
    def set_name(self,name):
        self.__name=name
    def set_quantity(self,qunt):
        self.__quantity=qunt
    def set_price(self,price):
        self.__price=price
    def display(self):
        print(f"productId : {self.__productId}")
        print(f"pr0duct name : {self.__name}")
        print(f"product quantity : {self.__quantity}")
        print(f"product price : {self.__price}")
    def add(self):
        total=0
        total=self.__quantity*self.__price
        return total
    

p1=Product()
p1.set_pro_id(101)
p1.set_name("laptop")
p1.set_price(50000)
p1.set_quantity(2)
p1.display()
total=p1.add()
print(f"total price : {total}")




