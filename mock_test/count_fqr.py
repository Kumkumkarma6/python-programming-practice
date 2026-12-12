# count frequency of each char in string
s="kumkum"
d={}
for i in s:
    if i in d:
        d[i]+=1
    else:
        d[i]=1
print(d)