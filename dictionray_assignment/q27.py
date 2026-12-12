# 27. Group words that are anagrams of one another.
#Example: ["eat", "tea", "bat", "ate"]
#Expected groups: ["eat", "tea", "ate"] and ["bat"]
d=["eat", "tea", "bat", "ate"]
result={}
for i in d:
    val="".join(sorted(i))
    if val in result:
        result[val].append(i)
    else:
        result[val]=[i]
print(list(result.values()))