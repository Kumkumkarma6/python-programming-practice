# Find the common keys between two dictionaries.

s1={'a': 10, 'b': 20,'c': 7}
s2={'b': 5, 'c': 7}
result=s1.copy()
for k in s2.keys():
    if k in result:
        print(k)