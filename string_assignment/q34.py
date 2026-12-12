
'''34. Compress a string by counting consecutive repeated characters.
Example: "aaabbccccd" → "a3b2c4d1" '''

s = "aaabbccccd"
count=0
word=""
ans=""
for ch in s:
    if ch in word:
        count+=1
    else:
        if word!="":
            ans+=word+str(count)
        word=ch
        count=1
ans+=word+str(count)
print(ans)
