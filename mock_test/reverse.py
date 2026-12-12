# Reverse a number without converting it into a string.
n=int(input("enter the number"))
temp=n
rev=0
while n>0:
    digit=n%10
    rev=rev*10+digit
    n//=10
print(rev)
