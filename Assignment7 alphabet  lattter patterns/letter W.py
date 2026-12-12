for i in range(1,6):
    for j in range(1,6):
        if j==1 or j==5:
            print("*",end=" ")
        elif (i==3 and j==3) or (i==4 and j==2) or (i==4 and j==4):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
