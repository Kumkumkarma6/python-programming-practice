# 16. Check whether two strings are anagrams.
#Example: "listen" and "silent" → True
def check_annagram(s1,s2):
    d1={}
    d2={}
    found=False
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
        found=True
    else:
        found=False
    return found
x=check_annagram("listen","silent")
print(x)
    
