#  Write a Java program to create a class with methods to search for flights and hotels, and to book and cancel reservations.

class TravelBooking:
    def __init__(self, flight, hotel, reservation):
        self.__flight = flight
        self.__hotel = hotel
        self.__reservation = reservation
    def search_flight(self):
        flight = input("Enter flight you want to search: ")
        if flight in self.__flight:
            print(f"Flight available: {flight}")
        else:
            print("Flight not available")
    def search_hotel(self):
        hotel = input("Enter hotel you want to stay: ")
        if hotel in self.__hotel:
            print(f"Hotel available: {hotel}")
        else:
            print("Hotel not available")
    def book_reservation(self):
        choice = input("Enter flight or hotel you want to book: ").lower()
        if choice == "flight":
            item = input("Enter flight name: ")
            if item in self.__flight:
                self.__reservation.append(item)
                print("Your flight booked successfully")
            else:
                print("Flight not available")
        elif choice == "hotel":
            item = input("Enter hotel name: ")

            if item in self.__hotel:
                self.__reservation.append(item)
                print("Hotel booked successfully")
            else:
                print("Hotel not available")
        else:
            print("Invalid choice")
    def cancel_reservation(self):
        choice = input("Enter reservation name to cancel: ")

        if choice in self.__reservation:
            self.__reservation.remove(choice)
            print("Reservation cancelled successfully")
        else:
            print("No booking exists")
    def display(self):
        print("Flights available:", self.__flight)
        print("Hotels available:", self.__hotel)
        print("Reservation status:", self.__reservation)

t1 = TravelBooking(
    ["mumbai to indore", "indore to mumbai", "indore to delhi"],
    ["raj palace", "taj hotel", "5 star"],
    [])
t1.search_flight()
t1.search_hotel()
t1.book_reservation()
t1.display()
t1.cancel_reservation()
t1.display()
