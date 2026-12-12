# 22. Find the second most frequent character.
s="aaabbcdefhhh"
d={}
for i in s:
    if i in d:
        d[i]+=1
    else:
        d[i]=1
print(d)
high=float("-inf")
sec_high=float("-inf")
for k,v in d.items():
    if v>high:
        sec_high=high
        high=v
    elif v<high and v>sec_high:
        sec_high=v

for k,v in d.items():
   if v==sec_high: 
     print(k,v)