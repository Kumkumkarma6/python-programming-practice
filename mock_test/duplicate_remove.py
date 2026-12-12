# duplicate remove from list
l=[1,2,6,2,3,4]
l1=[]
for i in l:
    if i in l1:
        continue
    l1.append(i)
print(l1)