a=[[2,2,2],[3,3,3],[4,4,4]]
b=[[2,2,2],[3,3,3],[4,4,4]]
c=[[0,0,0],[0,0,0],[0,0,0]]
for ri in range(len(a)):
    for ci in range(len(a[ri])):
        c[ri][ci]=a[ri][ci]+b[ri][ci]
print(c)
