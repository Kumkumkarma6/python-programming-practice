a=[[1,2,3],
   [4,5,6],
   [7,8,9]]
for ri in range(len(a)):
    for ci in range(len(a)):
        if ri==ci:
            print(a[ri][ri])