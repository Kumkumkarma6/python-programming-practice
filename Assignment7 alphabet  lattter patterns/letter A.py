

n=int(input("enter the number"))

for i in range(1,n+1):
    for _ in range(n,i,-1):
        print(" ",end="")
    for j in range(1,(2*i)):
        if j==1 or j==(2*i-1) or i==5:
            print("*",end="")
        else:
            print(" ",end="")
    print()
        