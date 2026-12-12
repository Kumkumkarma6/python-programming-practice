'''
A
A B
A   C
A     D
A B C D E


'''
num=64
for i in range(1,6):
    for j in range(1,i+1):
        if j==1 or j==i or i==5:
            print(chr(num+j),end=" ")
        else:
            print(" ", end=" ")
    print()

