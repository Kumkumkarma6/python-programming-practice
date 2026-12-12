# Replace every space with a hyphen (-). using function
def replace_space(s):
    l=list(s)
    print(l)
    for i in range(len(l)):
        if l[i]==" ":
           l[i]="-"
    return l
l=replace_space("kum kum   karma")
print("".join(l))

 