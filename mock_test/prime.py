n=int(input("enter thye number"))
if n<=1:
    print("not prime")
else:
    i=2
    while i*i<=n:
        if n%i==0:
            print("not prime")
            break
        i+=1
    else:
        print("prime")
