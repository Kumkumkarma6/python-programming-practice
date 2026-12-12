'''
Two Sum in Sorted Array


'''
l = [1, 2, 4, 6, 8, 9]
target = 10
left=0
right=len(l)-1
while left<right:
    total=l[left]+l[right]
    if total==target:
        print(l[left],l[right])
        break
    if total<target:
        left+=1
    else:
        right-=1
        

