# 6. Write a program to print absolute vlaue of a number entered by user. E.g.-
#INPUT: 1        OUTPUT: 1
#INPUT: -1        OUTPUT: 1

number= int(input("enter the number :"))

if number<0:
    number= -number
print(number)