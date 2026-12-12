n=int(input("enter the num"))
fact=1
for i in range(1,n+1):
    fact*=i
print(fact)

def fact(n):
    if n==1:
        return 1
    return n*fact(n-1)
result=fact(6)
print(result)
    