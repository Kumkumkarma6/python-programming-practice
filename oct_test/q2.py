'''Q2. Loops — Prime Numbers (5 Marks)

Write a program to print all prime numbers between 1 and 100. Do not use 
any built-in prime-checking function.

Expected output: 2, 3, 5, 7, 11, ... 97'''
#

for i in range(2, 101):
    prime_num = True
    for j in range(2, i):
        if i % j== 0:
            prime_num = False
            break
        else:
            print_num=True
    if prime_num:
        print(i,end=" ")