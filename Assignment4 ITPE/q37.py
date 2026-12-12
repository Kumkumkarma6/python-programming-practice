# 37) WAP to check whether entered number is palindrome or not
n=int(input("enter the number"))
temp=0
rev=0
length=0
while n!=0:
    length+=1
    n//=10

for i in range(length):
    digit=n%10
    rev=rev*10+digit
    n//=10

if temp==rev :
    print("pelindrom number")
else:
    print("not pelindrom")

