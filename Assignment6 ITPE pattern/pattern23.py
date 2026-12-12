'''
1
2 2
3   3
4     4
5 5 5 5 5


'''
for i in range(1,6):
    for j in range(1,i+1):
        if i==5 or j==1 or j==i:
            print(i,end=" ")
        else:
            print(" ",end=" ")
    print()