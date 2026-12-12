# wap to evalate the sum of the digit
n=int(input("enter the number"))
sum=0
length=len(str(n))
for i in range(length):
    digit=n%10
    sum+=digit
    n//=10
print(sum)