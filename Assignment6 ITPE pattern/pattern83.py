'''
   *
  *_* 
 *___* 
*_____*
 *___* 
  *_*
   *



'''
for i in range(1,5):
    for _ in range(4-i):
        print(" ",end="")
    for j in range(1,i+1):
        if j==1 or j==i :
            print("*",end=" ")
        else:
            print("_",end=" ")
    print()

for i in range(3,0,-1):
    for _ in range(4-i):
        print(" ",end="")
    for j in range(1,i+1):
        if j==1 or j==i:
            print("*",end=" ")
        else:
            print("_",end=" ")
    print()