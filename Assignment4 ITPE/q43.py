# 43) WAP to convert decima; number into binary number
num=int(input("enter the number"))
if num==0:
    print("0")
else:
    temp=num
    binary_con=0
    while temp>0:
        digit=temp%2
        binary_con+=digit
        temp//=2
    print(binary_con)
