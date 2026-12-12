s1="kumkum"
s=s1.lower()
left=0
right=len(s)-1
while left<right:
    if s[left]!=s[right]:
        print("not pelindrom")
        break
    left+=1
    right-=1
else:
    print("pelindrom")