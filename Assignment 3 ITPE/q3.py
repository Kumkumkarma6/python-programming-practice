# 3.A company decided to give bonus of 5% to employee if his/her year of service is more than 5 years.
#Ask user for their salary and year of service and print the net bonus amount.

salary=int(input("enter the salary of employee :"))
service_year= int(input("enter the year of service of employee :"))

if service_year>5:
    bonus=salary*5/100
    net_bonus_amount=salary+bonus
    print(f"salary with bouns : {net_bonus_amount}")
else:
    print(f"existing salary : {salary}")
