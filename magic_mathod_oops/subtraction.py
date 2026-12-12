# Create a class Money with an amount attribute.
#  Overload - to subtract the amount of one Money object from another.
class Money:
    def __init__(self,amount):
        self.__amount=amount
    def __sub__(self, so):
        temp_amount=self.__amount-so.__amount
        temp=Money(temp_amount)
        return temp
    def __str__(self):
        return f"final money : {self.__amount}"
m1=Money(50000)
m2=Money(60000)
m3=m2-m1
print(m3)

        
