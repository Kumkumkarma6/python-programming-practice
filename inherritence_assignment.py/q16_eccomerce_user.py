'''
16. E-commerce User Roles
User
Seller(User)
PremiumSeller(Seller)

'''
class User:
    def __init__(self,id,name):
        self.__id=id
        self.__name=name
    def display(self):
        print("id : ",self.__id)
        print("name :",self.__name)
class Seller(User):
    def __init__(self, id, name,store_name):
        super().__init__(id, name)
        self.__store_name=store_name
    def display(self):
        print("store name :",self.__store_name)
        return super().display()
class PremiumSeller(Seller):
    def __init__(self, id, name, store_name,discount):
        super().__init__(id, name, store_name)
        self.__discount=discount
    def display(self):
        print(f"discount : {self.__discount} %")
        return super().display()
p1=PremiumSeller(101,"kumkum","kuku store",10)
p1.display()


    








