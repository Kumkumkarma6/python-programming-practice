# 14. Remove all digits from a string.
def remove_digit(s):
    l=list(s)
    for i in l:
        if ord(i)>=48 and ord(i)<57:
            l.remove(i)
        else:
            print(i,end="")
remove_digit("kum kum  #4123")
