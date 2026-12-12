a = [[1,2,3,4],
     [5,6,8,9],
     [2,6,7,8]]

for i in range(len(a)):
    for j in range(len(a[i])-1, -1, -1):
        print(a[i][j], end=" ")
    print()
