# 24. Reverse every word without changing the word order.
#Example: "Python is easy" → "nohtyP si ysae"
def order_change(s):
    s1=s.split(" ")
    result=[]
    print(s1)
    for i in s1:
        l=list(i)
        print(l)
        left=0
        right=len(l)-1
        while left<right:
            l[left],l[right]=l[right],l[left]
            left+=1
            right-=1
        result.append("".join(l))
        
    return " ".join(result)
print(order_change("Python is easy"))




