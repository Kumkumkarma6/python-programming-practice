# 
#12. Write a Java program to create a class called "Airplane" with a flight number, destination, 
# and departure time attributes, and methods to check flight status and delay.
class Airplane:
    def __init__(self,flight_num,destination,depature_time):
        self.__flight_num=flight_num
        self.__destination=destination
        self.__depature_time=depature_time
        self.__status="on Time"
    def check_status(self):
       print("flight number :", self.__flight_num)
       print("designation  : ",self.__destination)
       print("depature_time : ",self.__depature_time)
       print("status :",self.__status)
    def check_delay(self,time):
       self.__status="delayed"
       print(f"your flight is delayed {time} minuts ")
a1=Airplane(101,"indore","11:00 am")
a1.check_status()
print("-------")

a1.check_delay(30)
a1.check_status()
        