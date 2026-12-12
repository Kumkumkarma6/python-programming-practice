# 153 → \(1^3 + 5^3 + 3^3 = 153\) → Armstrong
n=int(input("enter the number"))
if n<0:
    print("not armstrong")
else:
    count=len(str(n))
    temp=n
    total=0
    while temp>0:
        digit=temp%10
        total+=digit**count
        temp//=10
    if total==n:
        print("armstrong")
    else:
        print("not armstrong")


          

