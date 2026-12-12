#   WAP to check whether entered number is prime or not.

n=int(input("enter the number"))
i=2
count=0
while i<n:
    if n%i==0:
        count+=1
    i+=1
if count==0 and n>1:
    print("prime number")
else:
    print("not a prime number")
    
