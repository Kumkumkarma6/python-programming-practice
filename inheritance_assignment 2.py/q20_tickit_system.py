'''
20. Ticket Booking System
Problem Statement

Ticket prices differ by seat category.

Create:

abstract class Ticket

Child:

SilverTicket
GoldTicket
PlatinumTicket

'''
from abc import ABC,abstractmethod

class Ticket(ABC):
    @abstractmethod
    def book_ticket(self,quantity):
        pass
class SilverTicket(Ticket):
    def book_ticket(self,quantity):
        price=quantity*200
        print("Silver Ticket Booked")
        print("Total Amount: ₹",price)

class GoldTicket(Ticket):
    def book_ticket(self,quantity):
        price=quantity*500
        print("Gold Ticket Booked")
        print("Total Amount: ₹",price)

class PlatinumTicket(Ticket):
    def book_ticket(self,quantity):
        price=quantity*1000
        print("Platinum Ticket Booked")
        print("Total Amount: ₹",price)

silver=SilverTicket()
gold=GoldTicket()
platinum=PlatinumTicket()

while True:
    print("\n1. Silver Ticket")
    print("2. Gold Ticket")
    print("3. Platinum Ticket")
    print("4. Exit")

    choice=int(input("Enter choice: "))

    if choice==1:
        quantity=int(input("Enter quantity: "))
        silver.book_ticket(quantity)

    elif choice==2:
        quantity=int(input("Enter quantity: "))
        gold.book_ticket(quantity)

    elif choice==3:
        quantity=int(input("Enter quantity: "))
        platinum.book_ticket(quantity)

    elif choice==4:
        print("Thank you")
        break
    
    else:
        print("Invalid choice")