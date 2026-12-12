# 34. Compress a string by counting consecutive repeated characters.
#Example: "aaabbccccd" → "a3b2c4d1"
def compress_string(s):
    count = 0
    word = ""
    ans = ""
    for ch in s:
        if ch == word:
            count += 1
        else:
            if word != "":
                ans += word + str(count)
            word = ch
            count = 1
    if word != "":
        ans += word + str(count)
    return ans
s = "aaabbccccd"
print(compress_string(s))