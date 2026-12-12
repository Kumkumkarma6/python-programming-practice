# 8. Remove all spaces from a string.
s="kumkum karma"
l=list(s)
print(l)
for i in l:
    if i == " ":
        l.remove(i)
print("".join(l))

