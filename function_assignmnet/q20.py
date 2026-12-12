# 20. Remove duplicate characters while preserving their original order.
#Example: "programming" → "progamin"
def duplicate_char(s):
    result=[]
    for i in s:
        if i not in result:
            result.append(i)
        
    print("".join(result))
duplicate_char("programming")

'''
s="programming"
d={}
for i in s:
    if i in d:
        d[i]+=1
    else:
        d[i]=1
print(d)
for k,v in d.items():
    if v>1:
        d[k]=1
        break
    print("".join(d))




'''
            
