# 17. Find the first non-repeating character in a string.
#Example: "aabbcddee" → c
def check_non_repeating(s):
    d={}
    for i in s:
        if i in d:
            d[i]+=1
        else:
            d[i]=1
    for k,v in d.items():
        if v==1:
            print(k,v)
            break
check_non_repeating("kumkumab")

