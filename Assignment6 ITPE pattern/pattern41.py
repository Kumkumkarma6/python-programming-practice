'''
1 2 3 4 5 6
5 4 3 2 1
1 2 3 4
3 2 1
1 2
1


'''
for i in range(6,0,-1):
    for j in range(1,i+1):
        if i%2==0:
            print(j,end=" ")
        else:
            print(i, end=" ")
    print()