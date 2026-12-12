# 14. Remove all digits from a string.
s="kumkum12345"
result=""
for i in s:
    if i<"0" or i>"9":
        result+=i
print(result)
    