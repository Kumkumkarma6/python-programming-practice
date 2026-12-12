# 42) WAP to find out HCF of a number
a=int(input("enter the number"))
b=int(input("enter the number"))
if a<b:
    smaller=a
else:
    smaller=b
hcf=1
for i in range(1,smaller+1):
    if a%i==0 and b%i==0:
        hcf=i
    print(hcf)
