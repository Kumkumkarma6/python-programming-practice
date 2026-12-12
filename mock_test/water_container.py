h=[1,8,6,2,5,4,8,3,7]
left=0
right=len(h)-1
max_area=float("-inf")
while left<right:
    area=min(h[left],h[right])*(right-left)
    if area>max_area:
        max_area=area
    if h[left]<h[right]:
        left+=1
    else:
        right-=1
print(max_area)


