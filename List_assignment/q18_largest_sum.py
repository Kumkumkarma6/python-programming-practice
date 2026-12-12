'''
Find largest sum contigeous sub array
Given an array Arr[] of N integers. Find the contiguous sub-array(containing at least one number)
 which has the maximum sum and return its sum.

Example 1:
Input:
N = 5
Arr[] = {1,2,3,-2,5}
Output:
9
Explanation:
Max subarray sum is 9
of elements (1, 2, 3, -2, 5) which 
is a contiguous subarray.
Example 2:
Input:
N = 4
Arr[] = {-1,-2,-3,-4}
Output:
-1
Explanation:
Max subarray sum is -1 
of element (-1)
'''
a=[1,2,3,-2,5]
max_sum=a[0]
for i in range(len(a)):
    current_sum=0
    for j in range(i,len(a)):
        current_sum+=a[j]
        if current_sum>max_sum:
           max_sum=current_sum
print(max_sum)