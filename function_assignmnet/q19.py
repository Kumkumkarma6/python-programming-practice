# 19. Count the frequency of every character using a dictionar
#Example: "hello" → {'h': 1, 'e': 1, 'l': 2, 'o': 1}
def frequency(s):
    d={}
    for i in s:
        if i in d:
            d[i]+=1
        else:
            d[i]=1
    return d
x=frequency("hello")
print(x)
