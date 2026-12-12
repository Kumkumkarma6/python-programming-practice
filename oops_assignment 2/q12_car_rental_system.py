'''
12. Car Rental System
Problem

Create a car rental platform.

Requirements

Each car:

car number
model
rental price per day
availability
Functionalities
Rent car
Return car
Calculate rent amount
Prevent renting unavailable cars


'''
class Car:
    def __init__(self,car_num,model,price):
        self.__car_num=car_num
        self.__model=model
        self.__price=price
        self.__availability=True
    def rent_car(self):
        if self.__availability:
            self.__availability=False
            print("your car rented succesfully")
        else:
            print("car not avialable for rent")
    def return_car(self):
        if not self.__availability:
            self.__availability=True
            print("car returnd succesfully")
        else:
            print("car not on rent")
    def rent_amount(self):
        if not self.__availability:
           day=int(input("enter day you want to rent"))
           if day>0:
              total_amount=self.__price*day
              print(f"your total rent amount is: {total_amount} ")
           else:
               print("pls rent the car first")
c1=Car(1226,"tahr 2024",10000)
c1.rent_car()
c1.rent_amount()
c1.return_car()