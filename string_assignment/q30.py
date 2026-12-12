# 29. Remove a particular character from a string without using replace().
s="kumkum karma"
l=list(s)
print(l)
char=input("enter char you want to remove")
for i in l:
    if i== char:
        l.remove(i)

print("".join(l))