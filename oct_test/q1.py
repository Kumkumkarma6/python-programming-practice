''' Q1. If-Else — Number Classification (5 Marks)

Write a program that accepts an integer and checks whether it is a Harshad number.

A number is a Harshad number if it is divisible by the sum of its digits.

Example:

Input: 18

Output: Harshad Number (18 is divisible by 1 + 8 = 9)'''

n= int(input("enter the number"))
temp=n
sum=0
while n>0:
    d= n%10
    sum+=d
    n//=10
if  temp%sum==0:
    print("harshad number")
else:
    print("not harsad number")
