for i in range(1,6):
    for j in range(1,6):
        if j==1 or j==5 :
            print("*",end=" ")
        elif (i==j and j<4) or (i+j==6 and j>3):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()