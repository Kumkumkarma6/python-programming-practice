# . Check whether a string is a palindrome.
s="kumkum"
def check_pelindrom(s):
    l=list(s)
    left=0
    right=len(s)-1

    while left<right:
        l[left],l[right]=l[right],l[left]
        left+=1
        right-=1
    rev=("".join(l))
    if rev==s:
        print("pelindrom")
    else:
        print("not pelindrom")

check_pelindrom(s)
    


