# 23. Reverse the order of words in a sentence.
#Example: "Python is easy" → "easy is Python"
s="Python is easy" 
s1=s.split(" ")
left=0
right=len(s1)-1
while left<right:
    s1[left],s1[right]=s1[right],s1[left]
    left+=1
    right-=1
print(" ".join(s1))
