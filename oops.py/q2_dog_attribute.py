'''
2. Write a Java program to create a class called "Dog" with a name and breed attribute.
 Create two instances of the "Dog" class, set their attributes using the constructor and modify 
 the attributes using the setter
 methods and print the updated values.

'''
class Dog:
    def __init__(self,name,breed):
        self.__name=name
        self.__breed=breed
    def set_name(self,name):
        self.__name=name
    def set_breed(self,breed):
        self.__breed=breed
    def get_name(self):
        return self.__name
    def get__breed(self):
        return self.__breed
d1=Dog(" Max","• Labrador Retriever")
d2=Dog("Charlie","Beagle")
d1.set_name(" Rocky ")
d1.set_breed("German Shepherd")
d2.set_name("Bruno")
d2.set_breed("Golden Retriever")
print(f"dog 1 : name - {d1.get_name()}, breed - {d1.get__breed()}" )
print(f"dog 2 : name - {d2.get_name()}, breed - {d2.get__breed()}" )


    