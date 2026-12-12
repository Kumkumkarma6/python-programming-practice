text = "Madam"
temp=text.lower()
left=0
right=len(text)-1
while left<right:
    if temp[left]!=temp[right]:
        print("not pelindrom")
        break
    left+=1
    right-=1
else:
    print("pelindrom")

