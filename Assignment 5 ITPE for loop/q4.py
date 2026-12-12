# check number is armstrong or noot
n=int(input("enter the number"))
orignal=n
sum=0
length=len(str(n))
for i in range(length):
    digit=n%10
    sum=sum+digit**length
    n//=10
if orignal== sum:
    print("Armstrong number")
else:
    print("not armstrong number")