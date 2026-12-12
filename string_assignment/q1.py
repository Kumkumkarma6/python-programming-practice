# 1. Write a program to reverse a string without using slicing ([::-1]).
s="nitin"
l=list(s)
print(l)
left=0
right=len(l)-1
while left<right:
    l[left],l[right]=l[right],l[left]
    left+=1
    right-=1
rev="".join(l)
if rev==s:
    print("string is pelindrom")
else:
    print("not pelindrom")
    
