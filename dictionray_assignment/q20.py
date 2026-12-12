#20. Reverse a dictionary so that values become keys and keys become values.
#Assume all values are unique.
age={"a":20,"b":30,"c":10,"d":40,"e":50}
result={}
for k,v in age.items():
    result[v]=k
print(result)
    