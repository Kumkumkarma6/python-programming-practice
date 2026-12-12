# 11. Create a dictionary from two lists: one list contains keys and the
#other contains values. Do not use zip().
key=["a","b","c","d","e"]
val=[10,20,30,40,50]
result={}
for i in range(len(key)):
    result[key[i]]=val[i]
print(result)


