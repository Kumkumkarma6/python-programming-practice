'''
Find Maximum product contigeous sub array 

Given an array Arr[] that contains N integers (may be positive, negative or zero). Find the product of the 
maximum product subarray.
Example 1:
Input:
N = 5
Arr[] = {6, -3, -10, 0, 2}
Output: 180
Explanation: Subarray with maximum product
is [6, -3, -10] which gives product as 180.
Example 2:
Input:
N = 6
Arr[] = {2, 3, 4, 5, -1, 0}
Output: 120
Explanation: Subarray with maximum product
is [2, 3, 4, 5] which gives product as 120.

# dout
'''
a=[6, -3, -10, 0, 2]
max_pro=a[0]
for i in range(len(a)):
    current_pro=1
    for j in range(i,len(a)):
        current_pro*=a[j]

        if current_pro>max_pro:
           max_pro=current_pro
print(max_pro)
