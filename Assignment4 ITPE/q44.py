# 44) WAP to interchange first and last digit of a number
n=int(input("enter the number"))
temp=n
count=0

while temp!= 0:
    count+=1
    temp//=10

first=n//(10 ** (count-1))
last=n%10
middle=(n%(10**(count-1)))//10

new_number=last*(10**(count-1))+middle*10+first
print(new_number)
