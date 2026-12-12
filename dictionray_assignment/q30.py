# 30. Safely retrieve a value from a deeply nested dictionary. If any key is
#missing, return a default value such as "Unknown".
d={"s1":{"a":20,"b":30,"c":None}}
search_key=input("enter the key")
result="unknown"
for key,value in d.items():
    for k,v in value.items():
        if search_key == k:
            result=v
print(result)





