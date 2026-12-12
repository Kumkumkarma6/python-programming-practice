# 23. Reverse the order of words in a sentence.4123
#Example: "Python is easy" → "easy is Python"
def order_word(s):
    s1=s.split(" ")
    left=0
    right=len(s1)-1
    while left<right:
        s1[left],s1[right]=s1[right],s1[left]
        left+=1
        right-=1
    return " ".join(s1)
print(order_word("Python is easy"))


