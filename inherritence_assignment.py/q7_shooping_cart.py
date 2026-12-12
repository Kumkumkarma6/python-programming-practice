'''
7. Shopping Cart System
Base:

Product

Derived:

Electronics
Grocery
Clothing

Apply discounts.

'''
class Product:
        def discount(self,price,percent_discount):
             discounted_price=price*percent_discount//100
             return discounted_price

class Electronics(Product):
     def discount(self, price, percent_discount):
          return super().discount(price, percent_discount)
     
class Grocery(Product):
    def discount(self, price, percent_discount):
         return super().discount(price, percent_discount)
class Clothing(Product):
    def discount(self, price, percent_discount):
         return super().discount(price, percent_discount)
c1=Clothing()
print(c1.discount(5000,5))
g1=Grocery()
print(g1.discount(10000,15))
e1=Electronics()
print(e1.discount(20000,5))
        