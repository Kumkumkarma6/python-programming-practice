'''
A B C D E
A     D
A   C
A B
A
'''
n=64
for i in range(5,0,-1):
    for j in range(1,i+1):
        if i==5 or j==1 or j==i:
            print(chr(n+j),end=" ")
        else:
            print(" ",end=" ")
    print()
    
