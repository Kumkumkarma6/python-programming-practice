for i in range(1,6):
    for j in range(1,8):
        if i==j  and i<5:
            print("*",end=" ")
        elif i+j==8 and i<5:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()