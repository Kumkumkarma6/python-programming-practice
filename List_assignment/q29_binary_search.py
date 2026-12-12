# 29. Suppose a one-dimensional array AR containing integers is arranged in ascending order.
#  Write a java program to search for an integer from AR with the help of Binary search method
a=[10,20,30,40,50,60,70,80,90]
target=int(input("enter the element"))
left=0
right=len(a)-1
found=False
if left<right:
    mid=(left+right)//2

    if target==a[mid]:
        found = True
        

    elif target<a[mid]:
        right= mid-1
    else:
        left= mid+1
if found:
    print("elemnet found")
else:
    print("element not found")
