#  Given two dictionaries, return the keys whose values are equal in both.
d1={"a":10,"b":20,"c":30}
d2 = {"a": 10, "b": 50, "c": 30}
result=[]
for key in d1.keys():
    if key in d2 and d1[key]==d2[key]:
        result.append(key)
print(result)
