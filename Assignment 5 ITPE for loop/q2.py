# check number is pelindrom or not
n=int(input("enter the num "))
orignal=n
rev=0
length=len(str(n))
for i in range(length):
    digit=n%10
    rev=rev*10+digit
    n=n//10

if orignal== rev:
    print("pelindrom")
else:
    print("not pelindrom")
