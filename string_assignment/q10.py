# 10. Replace every space with a hyphen (-).
s="kumkum karma"
l=list(s)
print(l)
for i in range(len(l)):
    if l[i]== " ":
        l[i]="-"
print("".join(l))