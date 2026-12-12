'''
3. ATM Banking Simulator
Beginner–Intermediate
Concepts: Nested conditions, loops, functions
Requirements
 Verify a PIN.
 Display balance, deposit, withdrawal, and exit options.
 Prevent withdrawals exceeding the available balance.
Reject invalid amounts.
 Use separate functions for deposit, withdrawal, and balance enquiry.
Bonus: Allow only three PIN attempts.

'''
balance=50000
static_pin="kumkum@123"

def balance_enquiry(bal):
    return print(f"your current balance is : {bal}")

def deposit(bal,payment):
    if payment<=0:
        print("invalid payment")
    else:
        bal=bal+payment
    print(f"your current balance is: {bal} ")
    return bal



def withdrawal(bal,payment):
    if payment<=0:
        print("invalid payment")
    elif payment>bal:
        print("insufficiant balance")
    else:
        bal=bal-payment
    print(f"your current balance is: {bal} ")
    return bal

attempts=0
verification=False
while attempts<3:
    pin=input("enter your PIN")
    if pin==static_pin:
        verification=True
        print("correct PIN")
        break
    else:
        attempts+=1
        print("Incorrect PIN")
if verification==False:
    print("Maximum attempts reached. Access denied.")
while verification:
       print("please choose options")
       print("balance_enquiry")
       print("deposit ")
       print("withdrawal")
       print("exit")
       choice=input("choose an option")
       if choice=="balance_enquiry":
          result=balance_enquiry(balance)
       elif choice == "deposit":
           payment = int(input("Enter deposit amount: "))
           balance = deposit(balance, payment)
           
       elif choice=="withdrawal":
           payment=int(input("enter payment you want to withdrawal"))
           balance=withdrawal(balance,payment)
           #print(f"your current balance is: {balance} ")
       elif choice=="exit":
          print("procces complete")
          break







