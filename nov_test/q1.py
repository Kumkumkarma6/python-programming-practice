'''
Write a Python program to find the length of the longest substring that contains no repeating characters.

Example:
Input: abcabcbb
Output: 3

Explanation: "abc" is the longest substring.


'''
s1=" abcabcbb"
longest=""
for i in range(len(s1)):
    temp=""
    for j in range(i,len(s1)):
        if s1[j] in temp:
            break
        





