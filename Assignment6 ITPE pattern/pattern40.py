'''
5 5 5 5 5
4     4
3   3
2 2
1

'''
for i in range(5,0,-1):
    for j in range(1,i+1):
        if i==5 or j==1 or j==i:
            print(i,end=" ")
        else:
            print(" ",end=" ")
    print()
