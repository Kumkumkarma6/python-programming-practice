#. Write a python program to implement bubble sort algorithm
''' 
in bubble sort we compare adjcent elemnts if left element is larger then right elemnt to swap the both elements

'''
a=[5,3,8,1,2]
n=len(a)
for i in range(len(a)):
    for j in range(n-1-i):
        if a[j]>a[j+1]:
            a[j],a[j+1]=a[j+1],a[j]
print(a)