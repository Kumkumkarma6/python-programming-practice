'''
ABCDE
ABCD
ABC
AB
A

'''
num=65
for i in range(5,0,-1):
    for j in range(i):
        print(chr(num+j),end=" ")
    print()

