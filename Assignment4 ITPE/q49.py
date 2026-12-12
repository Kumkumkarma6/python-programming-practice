# 49) WAP to find out all the perfect numbers between two entered numbers
start=int(input("enter the number"))
end=int(input("enter the number"))
if start>end:
    start,end = end,start
for i in range(start,end+1):
    if i<=1:
        continue
    sum=0
    for j in range(1,i):
        if i%j==0:
            sum+=j

    if sum==i:
        print(i)
