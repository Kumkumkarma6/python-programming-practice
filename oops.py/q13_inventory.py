# 13. Write a Java program to create a class called "Inventory" with a collection of products and methods to add 
# and remove products, and to check for low inventory.
class Inventory:
    def __init__(self):
        self.__products={}
    def add_product(self,pro,qnt):
        self.__products[pro]=qnt
        print("your product is added")
    def remove_product(self,pro):
        if pro in self.__products:
           del self.__products[pro]
           print("your product delete succesfully")
        else:
            print("product not exist")

        def check_low_inventory(self):
            limit = 5

            for pro, qnt in self.__products.items():
                if qnt < limit:
                    print(pro, "has low inventory:", qnt)
                else:
                    print(pro, "stock is sufficient:", qnt)

obj = Inventory()
obj.add_product("Laptop", 10)
obj.add_product("Mouse", 3)
obj.add_product("Keyboard", 2)
obj.add_product("Monitor", 8)
obj.check_low_inventory()
obj.remove_product("Mouse")

    


