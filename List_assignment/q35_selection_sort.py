# Write a python program to implement selection sort algoritm
'''a=[5,3,8,1,2]
for i in range(len(a)-1):
    min_index=i
    for j in range(i+1,len(a)):
        if a[j]<a[min_index]:
            min_index=j
    a[i],a[min_index]=a[min_index],a[i]
print(a)
'''
a=[5,3,8,1,2]
for i in range(len(a)-1):
    for j in range(i+1,len(a)):
        if a[j]<a[i]:
            a[i],a[j]=a[j],a[i]
print(a)