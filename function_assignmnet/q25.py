# 25. Check whether a string contains only digits without using isdigit().
def check_isdigit(s):
    found=True
    for i in  s:
        if ord(i)<48 or ord(i)>57:
            found=False
            break       
    return found
x=check_isdigit("kumkum123")
y=check_isdigit("123")
print(x)
print(y)
        
        
