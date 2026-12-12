'''
6. Movie Ticket Booking System
Problem

Create a movie booking system.

Requirements

Each movie should have:

movie name
total seats
available seats
Functionalities
Book tickets
Cancel tickets
Prevent overbooking
Display seat availability
Concepts Practiced
state updates
validations
object behavior


'''
class movie:
    
    def __init__(self,name,total_seat):
        self.__name=name
        self.__total_seat=total_seat
        self.__available_seat=total_seat
        self.__booked_seat=0
    def book_ticket(self):
        num=int(input("enter number of tickit you want to book "))
        if num>0 or num>self.__available_seat:
            print("your ticket booked")
            self.__available_seat-=num
            self.__booked_seat+=num
        else:
            print("no seat available")
    def cancel_tickit(self):
        cancle_num=int(input("enter numm of tickit you want to cancle"))
        if cancle_num>0 and cancle_num<=self.__booked_seat:
            print("your tickt cancled")
            self.__available_seat+=cancle_num
        else:
            print("request canceled")
    def display(self):
        print(f"movie name :  {self.__name}")
        print(f"avialble seats : {self.__available_seat}")

m1=movie("dhurandhar",30)
m1.book_ticket()
m1.cancel_tickit()
m1.display()