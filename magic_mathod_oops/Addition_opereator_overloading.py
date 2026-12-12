# Create a class Distance with attributes kilometres and metres. Overload the + operator to
#  add two distance objects.
#  Handle metre conversion when the total exceeds 1000.
class Distance:
    def __init__(self,km,m):
        self.__km=km
        self.__m=m
    def __add__(self, sd):
        temp_km=self.__km+sd.__km
        temp_m=self.__m+sd.__m
        if temp_m>=1000:
            temp_km+=1
            temp_m-=1000
        temp=Distance(temp_km,temp_m)
        return temp
    def __str__(self):
        return f"{self.__km} km {self.__m} m"
d1=Distance(5,500)
d2=Distance(5,500)
d3=d1+d2
print(d3)