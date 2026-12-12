# 51) WAP to reverse all the numbers between two entered numbers
start=int(input("enter the number"))
end=int(input("enter the number"))
if start>end:
    start,end = end,start
for i in range(start,end+1):
    temp=i
    rev=0
    while i>0:
        digit=i%10
        rev=rev*10+digit
        i//=10
    print(rev)