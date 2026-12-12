'''
Car Info Manager
Create a class Car with fields: brand, model, and year.
Use setters to assign values. Create a method to print full car info.

'''
class Car:
    def __init__(self,brand,model,year):
        self.__brand=brand
        self.__model=model
        self.__year=year
    def car_brand(self,brand):
        self.__brand=brand
    def car_model(self,model):
        self.__model=model
    def car_year(self,year):
        self.__year=year
    def display_car_info(self):
        print(f"Car Brand : {self.__brand}")
        print(f"Car Model : {self.__model}")
        print(f"car year : {self.__year}")

c1=Car("maruti","q1",2025)
c1.car_brand("thar")
c1.car_model("e4")
c1.car_year(2025)
c1.display_car_info()