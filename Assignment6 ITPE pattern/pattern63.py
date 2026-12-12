'''



    *
   ***
  *****
 *******
*********

'''
n=5
for i in range(1,n+1):
    for s in range(5-i):
        print(" ",end=" ")

    for j in range(1,2*i):
        print("*",end=" ")
    print()