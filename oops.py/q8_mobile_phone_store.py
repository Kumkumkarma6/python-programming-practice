'''
Mobile Phone Store
Create a class Mobile with fields: brand, model, price.
Use setters to set values. Create a method to check if phone is affordable (price < 20000).

'''
class Mobile:
    def __init__(self):
        self.__brand=""
        self.__model=""
        self.__price=0
    def set_brand(self,brand):
        self.__brand=brand
    def set_model(self,model):
        self.__model=model
    def set_price(self,price):
        self.__price=price
    def check_affortable(self):
        if self.__price<20000:
            print("phone is affortable")
        else:
            print("not affortable")
m1=Mobile()
m1.set_brand("Iphone")
m1.set_model("18 pro max")
m1.set_price(180000)
m1.check_affortable()