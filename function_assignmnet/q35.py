# 35. Expand a compressed string.
#Example: "a3b2c4" → "aaabbcccc"
def expand_string(s):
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
    return result
s = "a3b2c4"
print(expand_string(s))
