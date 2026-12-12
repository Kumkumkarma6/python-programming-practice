# 41) WAP to find out LCM of a number
a=int(input("enter the number"))
b=int(input("enter the number"))

if a>b:
    max_num=a
else:
    max_num=b
lcm=max_num
while True:
    if lcm%a==0 and lcm%b==0:
        break
    lcm+=1
print(lcm)