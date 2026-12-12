'''

14. Restaurant Billing System
Problem

Create restaurant order system.

Requirements

Each order:

table number
ordered items
prices
Functionalities
Add items
Remove items
Calculate total bill
Add service tax using static method

'''
class Restaurent_billing:
    def __init__(self,table_number):
        self.__table_number=table_number
        self.__ordered_item={}
    def add_item(self):
        item=input("enter item you want to add")
        price=float(input("enter price of item"))
        quantity=int(input("enter quantity of item"))
        if item in self.__ordered_item:
          self.__ordered_item[item]["quantity"]+=quantity
        else:
          self.__ordered_item[item] = {"price": price,"quantity": quantity}
        print("your item added succesfully")
    def remove_item(self):
        item=input("enter item you want to remove")
        if item in self.__ordered_item:
            self.__ordered_item.pop(item)
            print("your item removed")
    @staticmethod
    def add_tax(total):
        tax=total*5/100
        return tax
    def calculate_total_bill(self):
        total=0
        for item,value in self.__ordered_item.items():
            price=value["price"]
            quantity=value["quantity"]
            total+=price*quantity
        return total
            
c1=Restaurent_billing(121)
c1.add_item()
total_bill=c1.calculate_total_bill()
tax=c1.add_tax(total_bill)
print(f"final bill : {total_bill+tax}")

    
            
            
    
            