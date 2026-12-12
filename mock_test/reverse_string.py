def reverse_string(stri):
    s=list(stri)
    left=0
    right=len(s)-1
    while left<right:
        s[left],s[right]=s[right],s[left]
        left+=1
        right-=1
    return "".join(s)
stri="kumkum"
print(reverse_string(stri))