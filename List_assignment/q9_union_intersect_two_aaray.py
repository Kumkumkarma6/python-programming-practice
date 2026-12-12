'''
Find the Union and Intersaction of two sorted array.
Given two arrays a[] and b[] of size n and m respectively. The task is to find union
between these two arrays. 
Union of the two arrays can be defined as the set containing distinct
elements from both the arrays. If there are repetitions, then only one occurrence of
element should be printed in the union.
Example 1:
Input:
5 3
1 2 3 4 5
1 2 3
Output: 
5
Explanation: 
1, 2, 3, 4 and 5 are the
elements which comes in the union set
of both arrays. So count is 5.
Example 2:
Input:
6 2 
85 25 1 32 54 6
85 2 
Output: 
7
Explanation: 
85, 25, 1, 32, 54, 6, and
2 are the elements which comes in the
union set of both arrays. So count is 7.

'''

a=[1,2,3,4,5,6,7]
b=[2,3,4]
i=0
j=0
union=[]
intersection=[]
while i<len(a) and j<len(b):
    if a[i]<b[j]:
        if len(union)==0 or union[-1]!=a[i]:
            union.append(a[i])
        i+=1
    elif b[j]<a[i]:
        if len(union)==0 or union[-1]!=b[i]:
            union.append(b[j])
        j+=1
    else:
        if len(union)==0 or union[-1]!=a[i]:
            union.append(a[i])
        if len(intersection)==0 or intersection[-1]!=a[i]:
            intersection.append(a[i])
        i+=1
        j+=1

while i<len(a):
    if len(union)==0 or union[-1]!=a[i]:
        union.append(a[i])
    i+=1
while j <len(b):
    if len(union)==0 or union[-1]!=b[j]:
        union.append(b[j])
    j+=1

print(union)
print(intersection)

        


