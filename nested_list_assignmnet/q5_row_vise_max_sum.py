a=[[1,2,3,4],
   [5,6,8,9],
   [2,6,7,8]]
max_sum=[]
for i in range(len(a)):
    row_sum=0
    for j in range(len(a[i])):
        row_sum+=a[i][j]
    print(row_sum)
    max_sum.append(row_sum)
print(f"maxsum: {max(max_sum)}")