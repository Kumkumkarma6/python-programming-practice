'''
17. Electricity Bill System
Problem

Generate electricity bill.

Requirements

Consumer should contain:

consumer id
units consumed
Functionalities
Calculate bill
Add surcharge using static method
Display bill summary
'''

class Consumer:
    def __init__(self, consumer_id, units):
        self.__consumer_id=consumer_id
        self.__units=units
        self.bill=0
    def calculate_bill(self):
        if self.__units<=100:
            self.__bill= self.__units * 5
        elif self.__units<= 200:
            self.__bill= (100 * 5)+(self.units - 100)* 7
        else:
            self.__bill = (100 * 5)+(100 * 7)+(self.__units - 200)*10
        return self.__bill
    @staticmethod
    def add_surcharge(amount):
        surcharge=amount * 0.05
        return amount+surcharge
    def display_bill(self):
        basic_bill=self.calculate_bill()
        final_bill=Consumer.add_surcharge(basic_bill)
        print("Consumer ID:", self.__consumer_id)
        print("Units Consumed:", self.__units)
        print("Basic Bill: Rs.", basic_bill)
        print("Final Bill: Rs.", final_bill)
c1 = Consumer(101, 250)
Consumer.add_surcharge(500)
c1.display_bill()
    
        