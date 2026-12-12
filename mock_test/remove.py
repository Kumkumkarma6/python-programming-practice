l = [1, 1, 1, 2, 2, 3, 3, 3, 4]
j=2
for i in range(2,len(l)):
    if l[i]!=l[j-2]:
        l[j]=l[i]
        j+=1
print(l[:j])