'''

30. Restaurant Management

Abstract:

Restaurant

Derived:

PizzaRestaurant
BurgerRestaurant

Prepare food differently.

'''
from abc import ABC,abstractmethod
class Restaurant(ABC):
    @abstractmethod
    def prepare_food(self):
        pass
class PizzaRestaurant(Restaurant):
    def __init__(self,order_id,customer_name,restaurent_name,size):
        self.__order_id=order_id
        self.__customer_name=customer_name
        self.__restaurent_name=restaurent_name
        self.__size=size
    def prepare_food(self):
        print("----Preparing pizza...")
        print("Preparing dough")
        print(f"Making {self.__size} pizza")
        print("Adding sauce and toppings")
        print("Baking pizza")
        print("Pizza is ready!")
    def __str__(self):
        return f"order id : {self.__order_id} \n customer name :{self.__customer_name}\n restaurent name  : {self.__restaurent_name} \n size of pizza : {self.__size}"
class BurgerRestaurant(Restaurant):
        def __init__(self,order_id,customer_name,restaurent_name,patty_type):
           self.__order_id=order_id
           self.__customer_name=customer_name
           self.__restaurent_name=restaurent_name
           self.__patty_type=patty_type
        def prepare_food(self):
                print("----Preparing burger...")
                print("Preparing burger buns")
                print(f"Cooking {self.__patty_type} patty")
                print("Adding vegetables")
                print("Adding cheese and sauces")
                print("Assembling burger")
                print("Burger is ready!")
        def __str__(self):
             return f"order id : {self.__order_id} \n customer name :{self.__customer_name}\n restaurent name  : {self.__restaurent_name} \n patty type  : {self.__patty_type}"
p1=PizzaRestaurant(101,"kumkum","Apna sweets","medium")     
p1.prepare_food()
b1=BurgerRestaurant(102,"kuku","gurukripa","potato")
b1.prepare_food()
        




        