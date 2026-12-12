# 35) WAP to count number of digits
n=int(input("enter the number"))
count=0
for i in range(n):
    if n>0:
        n//=10
        count+=1
    else:
        break
print(count)