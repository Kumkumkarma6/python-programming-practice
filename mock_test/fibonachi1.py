# 39)WAP to check whether entered number is strong or not
n=int(input("num"))
temp=n
sum=0
while temp>0:
    fact=1
    for i in range(temp):
        digit=temp%10
        fact*=i
        temp//=10
    sum+=fact
if sum==n:
    print("strong num")
else:
    print("not")
    
    