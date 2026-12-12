# 52) WAP to find out all the Armstrong numbers between two entered numbers
start=int(input("enter the number"))
end=int(input("enter the number"))
if start>end:
    start,end = end,start
for i in range(start,end+1):
    temp1=i
    length=0
    while temp1!=0:
        length+=1
        temp1//=10

    temp2=i
    sum=0
    while temp2>0:
        digit=temp2%10
        sum=sum+digit**length
        temp2//=10
    
    if sum == i:
        print(sum)
