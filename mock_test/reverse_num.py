temp=int(input("enter num"))
n=temp
rev=0
while n>0:
    digit=n%10
    rev=rev*10+digit
    n//=10
if rev==temp:
    print("pelindrom")
else:
    print("not pelindrom")