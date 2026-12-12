''' 58) WAP to convert decimal number into binary number without using array'''
num=int(input("enter the number"))
binary=0
i=1
while num!=0:
    rem=num%2
    binary=binary+rem*i
    num=num//2
    i=i*10
    num=num//2
    print(binary)