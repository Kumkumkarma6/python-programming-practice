for i in range(1,8):
    for j in range(1,8):
        if j==1:
            print("*",end=" ")
        elif (i==1 or i==4)and j <4:
            print("*",end=" ")
        elif (i==2 or i==3) and j==4:
            print("*",end=" ")
        elif j==i and i>4:
            print("*",end=" ")
        elif j==4 and i<5:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
