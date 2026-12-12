'''Q5. OOP Programming Question: Product Management System
Intermediate Level
 10 Marks


Problem Statement:

Develop a Product Management System using Python OOP concepts.

Create a class named Product with the following attributes:
- product_id
- product_name
- category
- price
Requirements
1. Create a Product class with an appropriate constructor.
2. Create at least 5 product objects with different prices.
3. Store all product objects inside a list.
4. Implement a method display_product() to display product details.
5. Find and display the product having the second-highest price.
6. Display all products whose price is greater than ₹10,000.
7. Calculate and display the average price of all products.
8. Product must be unique on the basis of id'''

class Product:
    def __init__(self,product_id,product_name,category,price):
        self.__product_id=product_id
        self.__product_name=product_name
        self.__category=category
        self.__price=price
    def display(self):
        print(f"product_id : {self.__product_id}")
        print(f"product_name : {self.__product_name}")
        print(f"category : {self.__category}")
        print(f"price : {self.__price}")
    def get_product_id(self):
        return self.__product_id
    def get_price(self):
        return self.__price
p1=Product(101,"laptop","electronics",50000)
p2=Product(102,"charger","electronics",1000)
p3=Product(103,"bottal","general",300)
p4=Product(104,"pen","stationary",20)
p5=Product(105,"book","stationar",500)
products=[p1,p2,p3,p4,p5]
unique_pro=set()
for i in products:
    product_id=i.get_product_id()
    if product_id in unique_pro:
        print("Duplicate product id found:")
        break
    unique_pro.add(product_id)
else:
    print("All product id unique")

print("--All product--")
for i in products:
    i.display()

print("--second higest price ---")

largest=float("-inf")
second_largest=float("-inf")
for i in products:
    price=i.get_price()
    if price>largest:
        second_largest=largest
        largest=price
    elif price>second_largest and price<largest:
        second_largest=price
print(f"Second High Price:{ second_largest}")

print("---product price more then 10000---")

for i in products:
    if i.get_price()>10000:
        i.display()
print("--average of all product price ---")
total = 0
for i in products:
    total+=i.get_price()
avg=total/len(products)
print(f"Average Product Price: {avg}")







