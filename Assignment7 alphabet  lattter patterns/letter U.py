for i in range(1,6):
    for j in range(1,5):
        if (j==1 or j==4) and i<4 :
            print("*",end=" ")
        elif i==4 and j!=1 and j!=4 :
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
