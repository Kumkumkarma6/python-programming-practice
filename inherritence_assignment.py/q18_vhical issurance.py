'''

18. Vehicle Insurance System
Vehicle
InsuredVehicle
Car

Calculate insurance amount.

'''
class Vehicle:
    def __init__(self,vhical_num,brand,model):
        self.__vhical_num=vhical_num
        self.__brand=brand
        self.__model=model

    def display(self):
        print(f"vhical_num :{self.__vhical_num}")
        print(f"vhical brand :{self.__brand}")
        print(f"(vhical model : {self.__model})")

class InsuredVehicle(Vehicle):
    def __init__(self, vhical_num, brand, model,vhical_price,insurance_rate):
        super().__init__(vhical_num, brand, model)
        self.__vhical_price=vhical_price
        self.__inssurance_rate=insurance_rate
        
    def calculate_inssurance(self):
        insurance=self.__vhical_price*self.__inssurance_rate/100
        print(f"insurance price : {insurance}")
    def display(self):
        print("vhical_price :",self.__vhical_price)
        print(f"insurance rate : {self.__inssurance_rate}")
        return super().display()
class Car(InsuredVehicle):
    def __init__(self, vhical_num, brand, model, vhical_price, insurance_rate):
        super().__init__(vhical_num, brand, model, vhical_price, insurance_rate)
    def calculate_inssurance(self):
        return super().calculate_inssurance()
    def display(self):
        return super().display()
c1=Car(2188,"thar","new",2000000,6)
c1.calculate_inssurance()
c1.display()