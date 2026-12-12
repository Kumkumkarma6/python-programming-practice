'''
1. Smart Calculator
Beginner
Concepts: if-elif-else, while, functions
Requirements
# Display a menu for addition, subtraction, multiplication, division, and modulus.
# Take two numbers from the user.
# Use separate functions for each operation.
# Handle division by zero.
# Repeat until the user selects Exit.
Bonus: Add power and floor division operations.'''

    
def addition(a,b):
    return a+b
    
def subtraction(a,b):
    return a-b
    
def multiplication(a,b):
    return a*b
    
def division(a,b):
    if b==0:
        print("you can not divided by zero")
    else:
        return a/b
        
def modulus(a,b):
    if b==0:
        print("can not take module by zero")
    else:
      return a%b
    
def power(a,b):
    if b==0:
        print(1)
    else:
        return(a**b)
  
def flloor_division(a,b):
    if b==0:
        print("can not divided by zero")
    else:
        return a//b
   

while True:
    print ("please enter your operation ")
    print( "+: Addition")
    print("- : subtraction")
    print( "* : multiplication")
    print( "/ : division")
    print( "% : modulus")
    print( "** : power")
    print("// : floor division")
    print("exit : for termination")
    operation=input("enter your opertaion:")
    num1=int(input("enter the number : "))
    num2=int(input("enter the number: "))
    if operation==exit:
        break
    if operation not in "+,-,/,*,%,**,//,exit":
        print("invalid operator")
    if operation=="+":
        result=addition(num1,num2)
        print(f"Addition : {result}")
    elif operation=="-":
       result=subtraction(num1,num2)
       print(f"subtraction :{result}")
    elif operation=="*":
       result=multiplication(num1,num2)
       print(f"multiplication: {result}")
    elif operation=="/":
       result=division(num1,num2)
       print(f"division : {result}")
    elif operation=="%":
       result=modulus(num1,num2)
       print(f"modulus :{result}")
    elif operation=="**":
       result=power(num1,num2)
       print(f"power : {result}")
    elif operation=="//":
       result=flloor_division(num1,num2)
       print(f"floor division {result}")

    
    
    
        