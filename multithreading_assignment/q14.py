'''
Q14. Thread-safe ticket booking

Create a TicketBooking class.
- Total available tickets = 10.
- Create 20 customer threads.
- Each customer attempts to book one ticket.
- Only 10 customers should successfully book tickets.
Use Lock.


'''


from threading import Thread, Lock
class TicketBooking:
    def __init__(self):
        self.tickets = 10
        self.lock = Lock()
    def book_ticket(self, customer):

        self.lock.acquire()
        try:
            if self.tickets > 0:
                self.tickets -= 1
                print(customer, "booking successful")
            else:
                print(customer, "No tickets available")

        finally:
            self.lock.release()
booking = TicketBooking()
threads = []
for i in range(1, 21):
    t = Thread(target=booking.book_ticket, args=(i,))
    threads.append(t)
    t.start()
for t in threads:
    t.join()
print("Remaining tickets:", booking.tickets)
