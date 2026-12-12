for i in range(1,8):
    for j in range(1,6):
        if j==1:
            print("*",end=" ")
        elif  (i+j==6):
            print("*",end=" ")
        elif (i==5 and j==3) or (i==6 and j==4 )or( i==7 and j==5):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()