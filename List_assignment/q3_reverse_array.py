# Q.3 Write a program to reverse the array.
a=[5,4,3,2,1]
left=0
right=len(a)-1

while left<right:
    a[left],a[right]=a[right],a[left]
    left+=1
    right-=1
print(a)