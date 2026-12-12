# Check whether a string is palindrome.
s=input("enter string")
left=0
right=len(s)-1
while left<right:
    if s[left]!=s[right]:
        print("not plindrom")
        break
    left+=1
    right-=1
else:
    print("pelindrom")
