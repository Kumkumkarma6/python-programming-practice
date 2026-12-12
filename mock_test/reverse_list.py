l=[2,3,4,56,6,8]
left=0
right=len(l)-1
while left<right:
    l[left],l[right]=l[right],l[left]
    left+=1
    right-=1
print(l)