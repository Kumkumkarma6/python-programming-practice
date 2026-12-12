# 26. Find the longest word in a sentence.
s="Python is easy kumkumkarma"
s1=s.split(" ")
high=float("-inf")
for i in range(len(s1)):
    if len(s1[i])>high:
        high=len(s1[i])
print(high,s1[i])
        
