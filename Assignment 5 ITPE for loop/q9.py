# count even and odd digit in a number
n= int(input("enter the number"))
count=0
count1=0

for i in range(n):

    if n==0:
        break

    digit=n%10
    if digit%2==0:
        count+=1
    else:
        count1+=1
    n//=10
print(f"for even number: {count}")
print(f"for odd number: {count1} ")