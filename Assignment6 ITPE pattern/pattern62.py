'''


      X 
     X X 
     X__X
    X____X
   X X X X X

''' 
n=5
for i in range(1,n+1):
    print(" "*(n-i),end=" ")

    for j in range(1,i+1):
        if i==5 or j==i or j==1:
            print("X",end=" ")
        else:
            print("_",end=" ")


    print()