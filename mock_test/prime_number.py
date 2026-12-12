# number dived by 1 and only itself 

n=int(input("enter the number"))#3 4
i=2
while i<=n//2:
    if n%i==0:
        break
    i+=1
if i>n//2 and n>1:
    print("prime number")
else:
    print("not prime")