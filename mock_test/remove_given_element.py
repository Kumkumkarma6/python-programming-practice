# Remove a Given Element from Array
l = [3, 2, 2, 3, 4, 2, 5]
target = 2
j=0
for i in range(len(l)):
    if l[i]!=target:
        l[j]=l[i]
        j+=1
print(l[:j])