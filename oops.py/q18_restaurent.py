# 18. Write a Java program to create a class called "Restaurant" with attributes for menu items, prices, and ratings,
#  and methods to add and remove items,
#  and to calculate average rating
class Restaurant:
    def __init__(self,menu,rating):
        self.__menu=menu
        self.__ratings=rating
    def add_items(self):
        item=input("enter item you want to add")
        price=float(input("enter price of your item"))
        self.__menu[item]=price
        print("your item added succeully")
    def remove_item(self):
        item=input("enter item you eant to remove")
        if item in self.__menu:
            self.__menu.pop(item)
            print("your item removed succesfully")
        else:
            print("item not exist")
    def dispaly_menu(self):
        for item,price in self.__menu.items():
            print(f"{item}: {price}")
    def avg_rating(self):
        length=len(self.__ratings)
        if length==0:
            print("no rating")
        else:
            avg = sum(self.__ratings) / len(self.__ratings)
            print(f"average rating : {avg}")

r1=Restaurant({"Pizza": 200, "Burger": 100, "Pasta": 150},[5,5.0,7.0,7.9])
r1.dispaly_menu()
r1.add_items()
r1.remove_item()
r1.avg_rating()





    