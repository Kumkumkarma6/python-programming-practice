# 46) WAP to find out the sum of first and last digit of a user entered number 
n=int(input("enter the number"))

last_digit=n%10

first_digit=n
while first_digit>=10:
    first_digit//=10
sum=first_digit+last_digit
print(sum)

