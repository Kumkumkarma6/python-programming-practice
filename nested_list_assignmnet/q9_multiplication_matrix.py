a=[[2,2,2,2],
   [3,3,3,3],
   [4,4,4,4]]
b=[[2,2,2,2],
   [3,3,3,3],
   [4,4,4,4]]
c=[[0,0,0,0],
   [0,0,0,0],
   [0,0,0,0]]

for i in range(len(a)):
    for j in range(len(b)):
        for k in range(len(a[0])):
            c[i][j] += a[i][k] * b[j][k]

print(c)
