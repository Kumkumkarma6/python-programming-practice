# 50) WAP to find out all the palindrome numbers between two entered numbers
start=int(input("enter the number"))
end=int(input("enter the number"))
if start>end:
    start,end = end,start

for i in range(start,end+1):
    temp=i
    rev=0
    while temp>0:
        digit=temp%10
        rev=rev*10+digit
        temp//=10


    if rev == i:
      print(i)
