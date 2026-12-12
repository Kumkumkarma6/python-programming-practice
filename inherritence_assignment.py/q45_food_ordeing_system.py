'''
45. Food Ordering Application

Implement:

menu
orders
payment
discounts

'''
from abc import ABC,abstractmethod
class Menu:
    def __init__(self,item):
        self.__item=item
    def show_item(self):
        print("---food menu ----")
        for k,v in self.__item.items():
            print(f"item : {k},price : {v} ")
    def get_price(self,item_name):
        if item_name in self.__item:
            return self.__item[item_name]
        
    
class Orders:
    def __init__(self):
        self.__order_items={}
    def add_items(self,item_name,quantity,menu):
        price=menu.get_price(item_name)
        if quantity<=0:
            print("invalid qnatity")
            
        elif item_name in self.__order_items:
            self.__order_items[item_name]+=quantity
        else:
            self.__order_items[item_name]=quantity
    def show_order(self):
        print("---your order -----")
        for k,v in self.__order_items.items():
            print(f"item : {k} , order : {v}")
    def calculate_bill(self,menu):
        total=0
        for k,v in self.__order_items.items():
            price=menu.get_price(k)
            bill=price*v
            total+=bill
        return total

        
class Payment(ABC):
    @abstractmethod
    def pay(self):
        pass
class UPI(Payment):
    def __init__(self,bill):
        self.__bill=bill
    def pay(self):
        print("bill pay with UPI :",self.__bill)
class COD(Payment):
    def __init__(self,bill):
        self.__bill=bill
    def pay(self):
        print("bill pay on Cash on delivery :",self.__bill)


class Discount:
    def apply_discount(self, bill):
        if bill>2000:
            discount=bill*10//100
        elif bill>1000:
            discount=bill*5//100
        else:
            discount=0
        final_bill=bill-discount
        return final_bill

        

menu_items = {"Pizza":250,"Burger":120,"Pasta":180}
m = Menu(menu_items)
m.show_item()
print(m.get_price("Pizza"))

order = Orders()
order.add_items("Pizza", 2, m)
order.add_items("Burger", 3, m)
order.add_items("Pizza", 1, m)
order.show_order()
print("Total Bill:", order.calculate_bill(m))

bill = order.calculate_bill(m)
print("Original Bill:", bill)

d = Discount()
final_bill = d.apply_discount(bill)
print("Final Bill:", final_bill)

bill_pay = UPI(final_bill)
bill_pay.pay()
        

        
    
