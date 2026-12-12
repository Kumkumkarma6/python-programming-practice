# 35. Expand a compressed string.
#Example: "a3b2c4" → "aaabbcccc"
s = "a3b2c4"
result = ""
i = 0
while i < len(s):
    ch = s[i]
    i += 1
    count = 0
    while i < len(s) and s[i].isdigit():
        count = count * 10 + int(s[i])
        i += 1
    result += ch * count
print(result)

