# 54) WAP to print all the even numbers between two entered numbers
start=int(input("enter the number"))
end=int(input("enter the number"))
if start>end:
    start,end = end,start

for i in range(start,end+1):
    
        if i%2==0:
            print(i)
        else:
            pass