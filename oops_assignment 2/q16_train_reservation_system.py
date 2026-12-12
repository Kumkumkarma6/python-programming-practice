'''
16. Train Reservation System
Problem

Design ticket reservation system.

Requirements

Train should contain:

train number
total seats
booked seats
Functionalities
Reserve seat
Cancel seat
Display available seats



'''
class TrainResevation:
    def __init__(self,tarin_num,toatal_seat,book_seat):
        self.__train_num=tarin_num
        self.__total_seat=toatal_seat
        self.__booked_seat=book_seat
        self.__available_seats=0
        
    def reserve_seat(self):
        num=int(input("enter number of seats you want to reserve"))
        available=self.__total_seat-self.__booked_seat
        if num<0:
            print("enter valid number")
        elif num>available:
            print("no seats avialable")
        else:
            self.__booked_seat+=num
            print("your seats reserved")


    def cancel_seat(self):
            num=int(input("enter number of seats you want to cancel"))
            if num<=0:
                 print("enter valid number")
            elif num<self.__booked_seat:
                 self.__booked_seat-= num
                 print("cancel succesfully")
            else:
                  print("Invalid cancellation request")

    def display(self):
        available = self.__total_seat - self.__booked_seat
        print("Train Number:", self.__train_num)
        print("Total Seats:", self.__total_seat)
        print("Booked Seats:", self.__booked_seat)
        print("Available Seats:", available)

t1=TrainResevation(124,30,0)

t1.reserve_seat()
t1.cancel_seat()
t1.display()