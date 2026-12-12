'''
19. Mobile Phone Hierarchy
Phone
Smartphone
AndroidPhone

Add Android features.


'''
class Phone:
    def __init__(self,phone_id,model,brand):
        self.__phone_id=phone_id
        self.__model=model
        self.__brand=brand
    def display(self):
        print(f"phone id : {self.__phone_id}")
        print(f"model :{self.__model}")
        print(f"brand : {self.__brand}")
        
class Smartphone(Phone):
    def __init__(self, phone_id, model, brand,ram,storage,battery_capacity):
        super().__init__(phone_id, model, brand)
        self.__ram=ram
        self.__storage=storage
        self.__battery_capacity=battery_capacity
    def display(self):
        print("ram :",self.__ram)
        print("storage :",self.__storage)
        print("battery capacity : ",self.__battery_capacity)
        return super().display()
class AndroidPhone(Smartphone):
    def __init__(self, phone_id, model, brand, ram, storage, battery_capacity,android_version,play_store,face_lock):
        super().__init__(phone_id, model, brand, ram, storage, battery_capacity)
        self.__android_version=android_version
        self.__play_store=play_store
        self.__face_lock=face_lock
    def update_version(self,updated_version):
        self.__android_version=updated_version
    def install_app(self):
        if self.__play_store:
            print("you can install any app")
    
    def display(self):
        print(f"android version : {self.__android_version}")
        print(f"play store : {self.__play_store}")
        print(f"face _lock :{self.__face_lock}")
        return super().display()
A1=AndroidPhone(102,2025,"vivo",8,128,"5hr/day",1.23,True,"yes")
A1.update_version(2.0)
A1.display()
        