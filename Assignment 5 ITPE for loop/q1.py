# wap to reverse a number
n=(input("enter the number"))
rev=0
length=len(str(n))

for i in range(n):
    digit=n%10
    rev=rev*10+digit
    n=n//10
print("reverse number :{rev}")