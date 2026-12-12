# 36) WAP to reverse a number
n=int(input("enter the number"))
temp=n
rev=0
length=0
while temp!=0:
    length+=1
    temp//=10

for i in range(length):
    digit=n%10
    rev=rev*10+digit
    n//=10
print(f"reverse number : {rev}")