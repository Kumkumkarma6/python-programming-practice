class Customer:
    def __init__(self,id,name,balance):
        self.__id=id
        self.__name=name
        self.__balance=balance
    def __str__(self):
        print("str called")
        return str(self.__id)+" "+self.__name+" "+str(self.__balance)
obj=Customer(100,"kumkum",1500000)
print(obj)
    