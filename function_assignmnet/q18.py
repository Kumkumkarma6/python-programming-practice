# 18. Find the first repeating character.
#Example: "programming" → r
def first_repeating(s):
    d={}
    for i in s:
        if i in d:
            d[i]+=1
        else:
            d[i]=1
    for k,v in d.items():
        if v>1:
            print(k,v)
            break
first_repeating("programming")

