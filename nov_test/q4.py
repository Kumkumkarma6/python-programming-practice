'''
Q4. String Compression

Write a program to compress a string by replacing consecutive repeated characters with the character followed by its frequency.
Input: aaabbccccdaa

Output: a3b2c4d1a2

'''

s1="aaabbccccdaa"
result=""
count=1
for i in range(len(s1)-1):
    if s1[i]==s1[i+1]:
        count+=1
    else:
        result+=s1[i]+str(count)
        count=1
#print(result)
result+=s1[-1]+str(count)
print(result)

