# 22. Find the second most frequent character.
def sec_frequent(s):
    d={}
    for i in s:
        if i in d:
            d[i]+=1
        else:
            d[i]=1
    max=float("-inf")
    sec_max=float("-inf")
    for k,v in d.items():
        if v>max:
           sec_max=max
           max=v
        elif v<max and v>sec_max:
            sec_max=v
    for k,v in d.items():
        if v==sec_max:
            print(k,v)
sec_frequent("kukukarma")
    


