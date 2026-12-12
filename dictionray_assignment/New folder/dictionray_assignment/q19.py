# Find all duplicate elements in a list and their frequencies.
l1=[2,4,1,5,2,4,3,5,5,1,1,1,1]
result={}
for i in l1:
    if i in result:
        result[i]+=1
    else:
        result[i]=1
print(result)
for k,v in result.items():
    if v>1:
        print(k,v)
