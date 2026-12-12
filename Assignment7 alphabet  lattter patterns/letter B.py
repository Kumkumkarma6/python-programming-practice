for i in range(1,8):
    for j in range(1,5):
        if j==1 :
            print("*",end=" ")
        elif (i==1 or i==4 or i==7)and j<4:
            print("*",end=" ")
        elif j==4 and i!=1 and i!=4 and i!=7:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()