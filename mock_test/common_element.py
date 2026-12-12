
# Find Common Elements in Two Sorted Arrays
a = [1, 2, 3, 4, 6, 8]
b = [2, 3, 5, 6, 7, 8]
c=[]
i=0
j=0
while i<len(a) and j<len(b):
    if a[i]==b[j]:
        c.append(a[i])
        i+=1
        j+=1
    elif a[i]<b[j]:
        i+=1
    else:
        j+=1
print(c)


