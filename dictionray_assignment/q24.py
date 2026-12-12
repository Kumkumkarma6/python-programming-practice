# 
'''24. Group a list of words according to their length.
    Example: ["cat", "apple", "dog", "mango"]
    Expected groups: 3 -> ["cat", "dog"], 5 -> ["apple", "mango"]'''
l=["cat", "apple", "dog", "mango"]
result={}
for str in l:
    key=len(str)
    if key in result:
        result[key].append(str)
    else:
        result[key]=[str]
print(result)
