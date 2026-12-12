'''
Given an unsorted array arr[] of size N having both negative and positive integers. The task is place all negative element
 at the end of array without changing the order of positive element and negative element.

Example 1:
Input : 
N = 8
arr[] = {1, -1, 3, 2, -7, -5, 11, 6 }
Output : 
1  3  2  11  6  -1  -7  -5

Example 2:
Input : 
N=8
arr[] = {-5, 7, -3, -4, 9, 10, -1, 11}
Output :
7  9  10  11  -5  -3  -4  -1


'''
a=[1, -1, 3, 2, -7, -5, 11, 6]
postive=[]
negative=[]

for i in range(len(a)):
    if a[i]>=0:
        postive.append(a[i])
    else:
        negative.append(a[i])
result=postive+negative
print(result)
