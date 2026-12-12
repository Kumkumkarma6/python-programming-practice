# 29. Remove a particular character from a string without using replace().
def remove_char(s,ch):
    l=list(s)
    for i in s:
        if i==ch:
            l.remove(i)
    return "".join(l)
x=remove_char("kumkum","m")
print(x)
