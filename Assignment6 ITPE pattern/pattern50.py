'''   
        A
      A B
    A - C
  A - - D
A B C D E
'''

for i in range (1,6):
    for s in range(5-i):
        print(" ",end=" ")
    n=64
    for j in range(1,i+1):
        if i==5 or j==1 or j==i:
            print(chr(n+j),end=" ")
        else:
            print("-",end=" ")
    print()