# 21. Find the most frequent character in a string.
def frequent(s):
    d={}
    for i in s:
        if i in d:
            d[i]+=1
        else:
            d[i]=1
    max=0
    for k,v in d.items():
        if v>max:
            max=v
            max_key=k
    print(max_key,max)
            
frequent("kumkumkarmaaaa")

    