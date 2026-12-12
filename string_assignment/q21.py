# 21. Find the most frequent character in a string.
s="kumkum karma"
d={}
for i in s:
    if i in d:
        d[i]+=1
    else:
        d[i]=1
print(d)
high=float("-inf")
for k,v in d.items():
    if v>high:
        high=v
        high_key=k

print(high_key,high)