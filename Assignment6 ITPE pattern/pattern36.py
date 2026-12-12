'''
E E E E E
D D D D
C C C
B B
A


'''
n=64
for i in range(5,0,-1):
    for j in range(i):
        print(chr(n+i),end=" ")
    print()