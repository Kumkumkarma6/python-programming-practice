# 48) WAP to find out the factors of all the numbers between two entered numbers
start=int(input("enter the number"))
end= int(input("enter the number"))
if start>end:
    start,end= end,start
for i in range(start,end+1):
    if i<=0:
        continue
    print(f" factors of number: {i}")
    for j in range(1,i+1):
        if i%j==0:
            print(j,end=" ")
    print()
