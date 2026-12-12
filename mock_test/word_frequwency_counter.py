sentence = "python is easy and python is powerful and python is popular"
s=sentence.split(" ")
print(s)
d={}
for i in s:
    if i in d:
        d[i]+=1
    else:
        d[i]=1
print(d)
high=float("-inf")
word=""
for k,v in d.items():
    if v>high:
        high=v
        word=k
    if v==1:
        print(k)
print(high)
