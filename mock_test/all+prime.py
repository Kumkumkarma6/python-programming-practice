start=int(input("enter num"))
end=int(input("enter num"))
for i in range(start,end+1):
    if i<=1:
        print("not prime")
    else:
        j=2
        while j*j<=i:
            if i%j==0:
                break
            j+=1
        else:
            print(i)