# check whether a string is a palindrome.
s="kumkum"
l=list(s)

left=0
right=len(l)-1
while left<right:
    l[left],l[right]=l[right],l[left]
    left+=1
    right-=1
    result=("".join(l))
print(result)
if result==s:
    print("pelindrom")
else:
    print("not pelindrom")
