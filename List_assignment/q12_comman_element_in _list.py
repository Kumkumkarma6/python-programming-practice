'''
Find common elements in three sorted arrays.
Given three arrays sorted in increasing order. Find the elements that are common in all three arrays.
Note: can you take care of the duplicates without using any additional Data Structure?
Example 1:
Input:
n1 = 6; A = {1, 5, 10, 20, 40, 80}
n2 = 5; B = {6, 7, 20, 80, 100}
n3 = 8; C = {3, 4, 15, 20, 30, 70, 80, 120}
Output: 20 80
Explanation: 20 and 80 are the only
common elements in A, B and C.


'''
A = [1, 20, 20, 20, 40, 80, 80]
B = [6, 7, 20, 20, 80, 80, 100]
C = [3, 4, 15, 20, 20, 30, 70, 80, 120]

i = 0
j = 0
k = 0
intersection = []

while i < len(A) and j < len(B) and k < len(C):
    if A[i] == B[j] == C[k]:
        if len(intersection) == 0 or intersection[-1] != A[i]:
            intersection.append(A[i])
        i += 1
        j += 1
        k += 1
    elif A[i] < B[j] and A[i] < C[k]:
        i += 1
    elif B[j] < A[i] and B[j] < C[k]:
        j += 1
    else:
        k += 1
print(intersection)