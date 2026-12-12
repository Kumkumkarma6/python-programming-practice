for i in range(1,6):
    for j in range(1,6):
        if j==1 or j==4 and i<4:
            print("*",end=" ")
        
        elif (i==1  or i==3  )and j<4 :
            print("*",end=" ")
        elif (i==2 or i==3) and j==4:
            print("*",end=" ")

        else:
            print(" ",end=" ")

    print()