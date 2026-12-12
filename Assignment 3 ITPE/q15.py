'''15. Write a python program to accept the cost price of a bike
    and display the road tax to be paid according to the 
    following criteria.
    Cost Price(In Rs)		Tax
     > 100000			 15%
     >50000 and <=100000	 10%
     <=50000			 5%	'''

price=int(input("enter the cost price of a bike in Rs "))

if price>100000:
    road_tax=price*15/100
    print(road_tax)
elif price>50000 and price<=100000:
    road_tax=price*10/100
    print(road_tax)
else:
    road_tax=price*5/100
    print(road_tax)


