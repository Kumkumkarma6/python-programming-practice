# 27. Find all duplicate characters and their frequencies.
def duplicate(s):
    d={}
    for i in s:
        if i in d:
            d[i]+=1
        else:
            d[i]=1
    for k,v in d.items():
        if v>1:
            print(k,v)
    print(d)
duplicate("kumkum")

