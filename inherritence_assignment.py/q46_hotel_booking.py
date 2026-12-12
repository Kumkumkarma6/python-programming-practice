'''
46. Hotel Booking System

Implement:

room types
booking
pricing


'''
from abc import ABC,abstractmethod
class HotelBooking(ABC):
    @abstractmethod 
    def book_room(self):
        pass

class Room:
    def __init__(self,room_num,room_type,price):
        self.__room_num=room_num
        self.__room_type=room_type
        self.__price_per_day=price
        self.__availability=True
    def __str__(self):
        print("---room details ---")
        return f"room no. {self.__room_num} \n room type :{ self.__room_type} \n price_one_one : {self.__price_per_day}"
    def get_room_price(self):
        return self.__price_per_day
    def get_room_availability(self):
        return self.__availability
    def update_availability(self,status):
        self.__availability=status

class Booking(HotelBooking):
    def __init__(self,customer_name,customer_contact,room,day):
        self.__name=customer_name
        self.__contact_no=customer_contact
        self.__day=day
        self.__room=room

    def __str__(self):
        print("---booking ----")
        return f"name : {self.__name} \n contact_no : {self.__contact_no}"

    def book_room(self):
        if self.__room .get_room_availability():
            print(f"your room booked for {self.__day} ")
            self.__room.update_availability(False)
        else:
            print("room not available")
    def get_room_booking_day(self):
        return self.__day
    

class Pricing:
    def __init__(self,room,book):
        self.__room=room
        self.__book=book
    def calculate_price(self):
        price=self.__room.get_room_price()*self.__book.get_room_booking_day()
        print("total price room booking : ",price)

    

room=Room(101,"single",1000)
book=Booking("kumkum",6267595519,room,5)
price=Pricing(room,book)
print(room)
print(book)
price.calculate_price()

        

     