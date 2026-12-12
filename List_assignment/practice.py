a=[6,-3,-10,0,2]
max_pro=a[0]
for i in range(len(a)):
    current_pro=1
    for j in range(i,len(a)):
        current_pro*=a[j]

        if current_pro>max_pro:
           max_pro=current_pro
print(max_pro)

