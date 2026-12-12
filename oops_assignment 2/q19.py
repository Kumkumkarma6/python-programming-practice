'''
19. Flight Reservation System
Problem

Create airline reservation software.

Requirements

Flight should contain:

flight number
total seats
booked seats
Functionalities
Book ticket
Cancel ticket
Prevent overbooking


'''
class Flight:
    def __init__(self,flight_number,total_seats):
        self.__flight_number=flight_number
        self.__total_seats=total_seats
        self.__booked_seats=0
    def book_ticket(self):
        if self.__booked_seats<self.__total_seats:
            self.__booked_seats+=1
            print("Ticket booked successfully")
        else:
            print("No seats available")
    def cancel_ticket(self):
        if self.__booked_seats>0:
            self.__booked_seats-=1
            print("Ticket cancelled successfully")
        else:
            print("No booked tickets to cancel")
    def display_details(self):
        available_seats=self.__total_seats-self.__booked_seats
        print("Flight Number:",self.__flight_number)
        print("Total Seats:",self.__total_seats)
        print("Booked Seats:",self.__booked_seats)
        print("Available Seats:",available_seats)

f1=Flight("AI101",3)
f1.book_ticket()
f1.book_ticket()
f1.book_ticket()
f1.book_ticket()
f1.display_details()
f1.cancel_ticket()
f1.display_details()