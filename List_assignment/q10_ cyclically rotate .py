# Write a program to cyclically rotate array by one
# a=[1,2,3,4,5]
#o/p = [5,1,2,3,4]
a=[1,2,3,4,5]
n=len(a)
last=n
print(a)
for i in range(n-1,0,-1):
    a[i]=a[i-1]
a[0]=last
print(a)