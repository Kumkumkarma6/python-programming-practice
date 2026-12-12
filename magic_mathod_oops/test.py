class Test:
    def __init__(self):
        self.__a=20
        self.__b="hello"
    def __str__(self):
        return str(self.__a)+" "+self.__b
obj=Test()
print(obj)