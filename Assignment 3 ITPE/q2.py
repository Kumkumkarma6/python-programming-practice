''' 
2.A shop will give discount of 10% if the cost of purchased quantity is more than 1000.
Ask user for quantity
Suppose, one unit will cost 100.
Judge and print total cost for user.

'''
one_unit_cost=100
quantity=int(input("enter the quantity"))
total_cost=one_unit_cost * quantity

if total_cost > 1000:
    discount= total_cost*10/100
    final_total_cost=total_cost - discount
    print(f"final total cost of user: {final_total_cost}")

else:
    print(f"total_cost: {total_cost}")