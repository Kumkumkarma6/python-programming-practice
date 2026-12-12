# wap to check its perfect number or not
# ex n=6 1,2,3 factors  1+2+3=num
n=int(input("enter the number"))
sum=0
for i in range(1,n):
    if n%i==0:
        sum+=i

if sum==n:
    print("perfect number")
else:
    print("not a perfect number")