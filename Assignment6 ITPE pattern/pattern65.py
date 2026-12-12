'''
    A
   ABC
  ABCDE
 ABCDEEF
ABCDEFGHI




'''
for i  in range(1,6):
    for s  in range(5-i):
        print(" ",end=" ")
    for j in range(1,2*i):
        print(chr(64+j),end=" ")
    print()