
# Create a class Product with product name and price. 
#Overload * to calculate the total price when multiplying a product object by its quantity.
class Product:
    def __init__(self,name,price):
        self.__name=name
        self.__price=price
    def __mul__(self, qnt):
        temp_name=self.__name
        temp_price=self.__price*qnt
        temp=Product(temp_name,temp_price)
        return temp
    def __str__(self):
        return f"product name : {self.__name} product total price : {self.__price}"
p1=Product("laptop",50000)
qnt=4
total_price= p1*qnt
#print(p1)
print(total_price)
        