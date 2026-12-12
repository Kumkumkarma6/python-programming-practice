# 7. Convert lowercase characters to uppercase without using upper().
# s = "inDor434e"  => "INDOR434E"
s = "inDor434e" 
result=""
for i in s:
    if i>="a" and i<="z":
        result+= chr(ord(i)-32)
    else:
        result+=i
print(result)
