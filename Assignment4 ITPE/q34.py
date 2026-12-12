# 34) WAP to check whether entered number is perfect or not
# 6= 2,1,3 facrtor of number equals to number
n=int(input("enter the number"))
sum=0
for i in range(1,n):
    if n%i==0:
        sum+=i
if sum==n:
    print("perfect number")
else:
    print("not perfect")

