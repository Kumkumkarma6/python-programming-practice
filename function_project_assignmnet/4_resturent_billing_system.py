'''
4. Restaurant Billing System
Beginner–Intermediate
Concepts: Loops, conditions, functions
Requirements
Display a menu with item prices.
Let customers select items and quantities.
Calculate the running bill.
Apply discounts based on the bill amount.
Calculate the final bill, including tax.
Bonus: Add coupon codes and repeat-order functionality.


'''
print("= RESTAURANT MENU =")
print("1. Pizza - ₹150")
print("2. Burger - ₹80")
print("3. Sandwich - ₹60")
print("4. Pasta  - ₹120")
print("5. Coffee - ₹40")
print("6. Exit")

def calculate_total(price, quantity):
    return price * quantity


def calculate_discount(bill):
    if bill>=1000:
        a= bill*10/100
        bill-=a
    return bill

def calculate_total_bill(bill):
    tax=bill*5/100
    bill+=tax
    return bill

def apply_coupan(bill):
    coupon = input("Enter coupon code (SAVE10 / NOCOUPON): ")
    if coupon == "SAVE10":
        discount = bill * 10 / 100
        bill -= discount
        print("Coupon applied! 10% extra discount.")
    elif coupon == "NOCOUPON":
        print("No coupon applied.")
    else:
        print("Invalid coupon code.")

    return bill

bill=0
while True:
    item=input("enter item : ")
    #quantity=int(input("enter quantity of item :"))
    if item=="1":
        price=150
    elif item=="2":
        price=80
    elif item=="3":
        price=60
    elif item=="4":
        price=120
    elif item=="5":
        price=40
    elif item=="6":
        break
    else:
        print("invalid items")
        continue
    quantity=int(input("enter quantity of item :"))
    if quantity<=0:
        print("invalid quantity")
        continue
    item_total = calculate_total(price, quantity)
    bill += item_total

    print(f"Item total: {item_total}")
    print(f"Running bill: {bill}")
    print(f"Your total bill is: {bill}")


discounted_bill = calculate_discount(bill)
coupon_bill = apply_coupan(discounted_bill)
final_bill = calculate_total_bill(coupon_bill)

print("Original bill:", bill)
print("Bill after discounts:", coupon_bill)
print("Final bill including tax:", final_bill)








