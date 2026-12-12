# 45) WAP to find out the sum of all the digits of a number
n=int(input("enter the number"))
temp=n
sum=0
length=0
while temp!=0:
    length+=1
    temp//=10

for i in range(length):
    digit=n%10
    sum=sum+digit
    n//=10
print(sum)
