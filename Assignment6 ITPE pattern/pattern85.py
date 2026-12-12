'''
    1
   212
  32123
 4321234
543212345

'''



for i in range(1,6):
    for s in range(5-i):
        print(" ",end=" ")
    for j in range(i,1,-1):
            print(j,end=" ")
    for j in range(1,i+1):
         print(j,end=" ")
    print()
        