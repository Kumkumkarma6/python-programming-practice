# wap number is strong or not
#n=145
# 1!=1
#4!=4*3*2*1=24
#5!=5*4*3*2*1=120
#1+24+120=145

n=int(input("enter the number"))
temp=n
sum=0
while n>0:
    digit=n%10

    fact=1
    for i in range(1,digit+1):
    
      fact*=i
    sum+=fact
    n//=10

if sum==n:
    print("strong number")
else:
    print("not a strong number")