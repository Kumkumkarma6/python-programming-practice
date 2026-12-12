# 21. Combine two dictionaries by adding the values of common keys.
#Example: {'a': 10, 'b': 20} and {'b': 5, 'c': 7}
#Expected: {'a': 10, 'b': 25, 'c': 7}
s1={'a': 10, 'b': 20}
s2={'b': 5, 'c': 7}
result=s1.copy()
for k,v in s2.items():
    if k in result:
        result[k]=result[k]+v
    else:
        result[k]=v
print(result)



    
