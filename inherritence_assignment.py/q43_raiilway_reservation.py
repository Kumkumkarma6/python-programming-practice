'''
43. Railway Reservation System

Classes:

Passenger
Ticket
Train

Add booking logic.

'''
from abc import ABC,abstractmethod
import random
class Passenger:
    def __init__(self,name,age,gender):
        self.__name=name
        self.__age=age
        self.__gender=gender

    def get_passenger_details(self):
        return self.__name,self.__age,self.__gender

class Train(ABC):
    @abstractmethod
    def calculate_fare(self):
        pass
    @abstractmethod
    def get_train_details(self):
        pass
class Sleeper_train(Train):
    def __init__(self,train_num,train_name,source,destination,seats):
        self.__train_num=train_num
        self.__train_name=train_name
        self.__source=source
        self.__destination=destination
        self.__total_seats=seats
        self.__available_seats=seats
    def calculate_fare(self):
        return 1000
    def get_train_details(self):
        return self.__train_name, self.__train_num, self.__source, self.__destination
    def get_available_seats(self):
        return self.__available_seats
    def book_seats(self):
        if self.__available_seats > 0:
            seat_no = self.__total_seats-self.__available_seats + 1
            self.__available_seats-=1
            return seat_no
        return None
    def release_seat(self):
        if self.__available_seats<self.__total_seats:
            self.__available_seats+=1
class AC_train(Train):
    def __init__(self,train_num,train_name,source,destination,seats):
        self.__train_num=train_num
        self.__train_name=train_name
        self.__source=source
        self.__destination=destination
        self.__total_seats=seats
        self.__available_seats=seats
    def calculate_fare(self):
        return 1000
    def get_train_details(self):
        return self.__train_name, self.__train_num, self.__source, self.__destination
    def get_available_seats(self):
        return self.__available_seats
    def book_seats(self):
        if self.__available_seats > 0:
            seat_no = self.__total_seats-self.__available_seats + 1
            self.__available_seats-=1
            return seat_no
        return None
    def release_seat(self):
        if self.__available_seats<self.__total_seats:
            self.__available_seats+=1


class Ticket:
    def __init__(self,passenger,train,seat_num):
        self.__pnr=random.randint(100000, 999999)
        self.__passenger=passenger
        self.__train=train
        self.__seat_num=seat_num
        self.__fare=train.calculate_fare()
        self.__status="Confirmed"

    def get_pnr(self):
        return self.__pnr

    def get_status(self):
        return self.__status

    def cancel(self):
        if self.__status=="Confirmed":
            self.__status="Cancelled"
            self.__train.release_seat()
            return True
        return False
    def display_ticket(self):
        name, age, gender = self.__passenger.get_passenger_details()
        train_name, train_no, source, destination = self.__train.get_train_details()
        print("\n------ RAILWAY TICKET ------")
        print("PNR:", self.__pnr)
        print("Passenger:", name)
        print("Age:", age)
        print("Gender:", gender)
        print("Train:", train_name)
        print("Train Number:", train_no)
        print("Route:", source, "to", destination)
        print("Seat Number:", self.__seat_num)
        print("Fare: Rs.", self.__fare)
        print("Status:", self.__status)


class RailwayReservation:
    def __init__(self):
        self.__bookings = []
    def book_ticket(self, passenger, train):
        seat_num = train.book_seats()
        if seat_num is None:
            print("Sorry! No seats available.")
            return
        ticket = Ticket(passenger, train, seat_num)
        self.__bookings.append(ticket)
        print("Ticket booked successfully!")
        ticket.display_ticket()

    def cancel_ticket(self, pnr):
        for ticket in self.__bookings:
            if ticket.get_pnr() == pnr:
                if ticket.cancel():
                    print("Ticket cancelled successfully!")
                else:
                    print("Ticket already cancelled!")
                return
        print("Invalid PNR!")



sleeper=Sleeper_train(12415, "Indore Express", "Indore", "Mumbai", 2)
ac=AC_train(12951, "Mumbai Express", "Indore", "Mumbai", 3)
p1 = Passenger("Rahul", 25, "Male")
p2 = Passenger("Priya", 22, "Female")
p3 = Passenger("Aman", 28, "Male")
reservation=RailwayReservation()
reservation.book_ticket(p1, sleeper)
reservation.book_ticket(p2, ac)
reservation.book_ticket(p3, sleeper)
print("\n--- Available Seats ---")
print("Sleeper:", sleeper.get_available_seats())
print("AC:", ac.get_available_seats())
pnr = int(input("\nEnter PNR to cancel: "))

reservation.cancel_ticket(pnr)
print("\n--- Updated Available Seats ---")
print("Sleeper:", sleeper.get_available_seats())
print("AC:", ac.get_available_seats())

    



        
        