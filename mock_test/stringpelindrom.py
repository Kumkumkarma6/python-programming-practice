def is_pelindrom(s1):
    left=0
    right=len(s1)-1
    while left<right:
        if s1[left]!=s1[right]:
            return False
        left+=1
        right-=1
    return True
s="madam"
print(is_pelindrom(s))
