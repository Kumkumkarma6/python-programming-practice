'''
11. E-Commerce Product System
Problem

Create product system for online store.

Requirements

Each product should have:

product name
price
category
Functionalities
Apply GST using static method
Apply category discount
Display final price
Concepts Practiced
static methods
calculations
reusable logica

'''
class E_commerce:
    def __init__(self,product_name,price,category):
        self.__product_name=product_name
        self.__price=price
        self.__category=category
    @staticmethod
    def Gst(bill):
       gst=bill*18/100
       return bill+gst
    def category_discount(self):
        if self.__category=="electronics":
            discount=self.__price*10/100   
        elif self.__category == "clothing":
            discount=self.__price*20/100       
        elif self.__category == "books":
            discount=self.__price*15/100  
        else:
            discount=0
        discounted_price=self.__price-discount
        return discounted_price
    def display(self):
        print(f"product_name : {self.__product_name}")
        discounted_price=self.category_discount()
        final_price = E_commerce.Gst(discounted_price)
        return final_price
p1=E_commerce("laptop",50000,"electronics")
p1.category_discount()
final_price=p1.display()
print("final price :",final_price)
