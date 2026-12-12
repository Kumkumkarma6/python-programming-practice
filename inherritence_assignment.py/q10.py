'''
10. Movie Ticket Booking
Parent:

Ticket

Derived:

GoldTicket
PlatinumTicket
VIPTicket

Apply pricing logic.

'''
class Ticket:
    def price(self):
        return 0
class GoldTicket(Ticket):
    def price(self):
        return super().price()+500
class PlatinumTicket(Ticket):
    def price(self):
        return super().price()+1000
        
class VIPTicket(Ticket):
    def price(self):
         return super().price()+2000
v1=VIPTicket()
print(v1.price())
p1=PlatinumTicket()
print(v1.price())
g1=GoldTicket()
print(g1.price())
    