# 33. Write a python program to impelment binary search algorithm
a=[1,2,3,4,5,6,7,8,9]
target=int(input("enter the number"))
left=0
right=len(a)-1
found=False
while left<=right:
    mid = (left+right)//2
    if target==a[mid]:
        found=True
        break
    elif target>a[mid]:
        left=mid+1
    else:
        right=mid-1
if found:
    print("element found")
else:
    print("element not found")