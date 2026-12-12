'''  
2. Vehicle System

Create parent class Vehicle.

Child classes:

Car
Bike
Bus

Add methods:

start()
stop()


'''
class Vehical:
    def start():
        pass
    def stop():
        pass
class Car(Vehical):
    def start(self):
        print("car started")
    def stop(self):
        print("car stop")
class Bike(Vehical):
    def start(self):
        print("bike start")
    def stop(self):
        print("bike stop")
class Bus(Vehical):
    def start(self):
        print("bus start")
    def stop(self):
        print("bus stop")
c1=Car()
c1.start()
c1.stop()
b1=Bike()
b1.start()
b1.stop()

