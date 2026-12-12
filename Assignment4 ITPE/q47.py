# 47) WAP to print tables of all the numbers between two entered numbers
start=int(input("enter the number"))
end=int(input("enter the number"))

if start>end:
    start,end=end,start

for i in range(start,end+1):
    for j in range(1,11):
        print(f"{i}*{j}={i*j}")