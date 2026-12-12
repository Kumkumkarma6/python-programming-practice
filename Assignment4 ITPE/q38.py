# 38) WAP to check whether entered number is Armstrong or not
n=int(input("enter the number"))
temp=n
sum=0
length=0
count_temp=n

while count_temp!=0:
    length+=1
    count_temp//=10

for i in range(length):
    digit=n%10
    sum=sum+digit**length
    n//=10

if temp==sum:
    print("Armstrong number")
else:
    print("not armstrong")
