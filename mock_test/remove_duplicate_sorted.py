'''
Remove Duplicates from a Sorted Array

'''
l = [1, 1, 2, 2, 3, 4, 4, 5, 5]
j=0
for i in range(1,len(l)):
    if l[i]!=l[j]:
        j+=1
        l[j]=l[i]
print(l[:j+1])
        
