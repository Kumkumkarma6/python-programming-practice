class Time:
    def __init__(self,hrs,min,sec):
        self.__hrs=hrs
        self.__min=min
        self.__sec=sec

    def add(self,first_time,sec_time):
        temp=Time(0,0,0)
        temp.__hrs=first_time.__hrs + sec_time.__hrs
        temp.__min=first_time.__min + sec_time.__min
        temp.__sec=first_time.__sec +sec_time.__sec

        if temp.__min>=60:
            temp.__hrs+=1
            temp.__min-=60
        if temp.__sec>=60:
            temp.__min+=1
            temp.__sec-=60
        return temp



    def display(self):
        print(f"{self.__hrs} hr {self.__min} min {self.__sec} sec")
        
t1=Time(1,30,30)
t2=Time(2,30,30)
t1.display()
t2.display()
t3=t1.add(t1,t2)
t3.display()