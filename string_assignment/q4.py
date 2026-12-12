# 4. Count uppercase letters, lowercase letters, digits, and special characters.
s="KumKum#123"
up=0
lw=0
sc=0
dc=0
l=list(s)
print(l)

for ch in s:
    asci=ord(ch)
    if asci>=65 and asci<=92:
        up+=1
    elif asci>92 and asci<=122:
        lw+=1
    elif asci>=48 and asci<=57:
        dc+=1
    else:
        sc+=1
print(up)
print(lw)
print(sc)
print(dc)
