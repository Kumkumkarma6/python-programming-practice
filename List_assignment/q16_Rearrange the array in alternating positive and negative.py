'''
Rearrange the array in alternating positive and negative items
Given an unsorted array Arr of N positive and negative numbers. Your task is to 
create an array of alternate positive and negative numbers without changing the
relative order of positive and negative numbers.
Note: Array should start with positive number.

Example 1:
Input: 
N = 9
Arr[] = {9, 4, -2, -1, 5, 0, -5, -3, 2}
Output:
9 -2 4 -1 5 -5 0 -3 2
Example 2:
Input: 
N = 10
Arr[] = {-5, -2, 5, 2, 4, 7, 1, 8, 0, -8}
Output:
5 -5 2 -2 4 -8 7 1 8 0 

'''
a=[9, 4, -2, -1, 5, 0, -5, -3, 2]
positive=[]
negative=[]

for i in a:
    if i>=0:
        positive.append(i)
    else:
        negative.append(i)
result=[]
i=0
j=0
while i<len(positive) and j<len(negative):
    result.append(positive[i])
    result.append(negative[j])
    i+=1
    j+=1
print(result)
