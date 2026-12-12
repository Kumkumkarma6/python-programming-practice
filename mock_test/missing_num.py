l=[1,2,4,5,6,7]
for i in range(len(l)):
    if l[i-1]<i<l[i+1]:
        print(l[i])