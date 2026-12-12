#Count the frequency of each character in a string.
#Example: "hello" -> {'h': 1, 'e': 1, 'l': 2, 'o': 1}
s="hello"
result={}
for i in s:
    if i in result:
        result[i]+=1
    else:
        result[i]=1
print(result)

