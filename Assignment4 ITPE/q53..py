# 53) WAP to print all the strong numbers between two entered numbers
start=int(input("enter the number"))
end=int(input("enter the number"))
if start>end:
    start,end = end,start
for i in range(start,end+1):
    temp=i
    sum=0
    while temp>0:
        digit=temp%10

        fact=1
        for j in range(1,digit+1):
           fact=fact*j
        sum=sum+fact
        temp//=10

    if sum == i:
        print(i)