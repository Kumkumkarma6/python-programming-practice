# 56) WAP to print factorial of all the numbers between two entered numbers
start=int(input("enter the number"))
end=int(input("enter the number"))

for i in range(start,end+1):
    fact=1
    for j in range(1,i+1):
        fact=fact*j
    print(fact)