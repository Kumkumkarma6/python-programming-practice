class Distance:
    def __init__(self,km,m):
        self.__km=km
        self.__m=m
    def add(self,sd):
        
        temp_km=self.__km+sd.__km
        temp_m=self.__m+sd.__m

        if temp_m>=1000:
            temp_km=temp_m//1000
            temp_m=temp_m%1000
        temp = Distance(temp_km, temp_m)
        return temp
    def __str__(self):
        return str(self.__km)+"km"+str(self.__m)+"m"
d1=Distance(7,200)
d2=Distance(2,700)
distance=d1.add(d2)
print(distance)
    

        