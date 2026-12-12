'''

1 
1 0
1   1
1     0
1 0 1 0 1

'''
for i in range(1,6):
    for j in range(1,i+1):
        if j==1 :
            print("1", end=" ")
        elif j==1:
            print(i%2,end=" ")
        elif i==5:
            print(j%2,end=" ")
        else:
            print(" ",end=" ")
    print()