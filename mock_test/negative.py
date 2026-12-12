start=int(input("enter num"))
end=int(input("enter num"))
while start<=end:
    n=start
    if n<=1:
        print("not prime")
    else:
        i=2
        while i*i<=n:
            if n%i==0:
                break
            i+=1
        else:
          print(n)

    start+=1


