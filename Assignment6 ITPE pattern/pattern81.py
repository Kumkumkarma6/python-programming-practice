'''
     *
    *_*
   *_*_*
  *_*_*_*
   *_*_*
    *_*
     *  

'''
for i in range(1,5):
    for s in range(4-i):
        print("",end="")
    for j in range(1,i+1):
            print("*",end=" ")
    print()

for i in range(3,0,-1):
    for s in range(4-i):
        print(" ",end="")
    for j in range(1,i+1):
            print("*",end=" ")
    print()