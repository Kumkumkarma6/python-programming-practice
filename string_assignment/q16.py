# 16. Check whether two strings are anagrams.
#Example: "listen" and "silent" → True
s1="eat"
s2="tea"
d1={}
d2={}

for i in s1:
    if i in d1:
        d1[i]+=1
    else:
        d1[i]=1
for i in s2:
    if i in d2:
        d2[i]+=1
    else:
        d2[i]=1
if d1==d2:
    print(True)
else:
    print(False)



