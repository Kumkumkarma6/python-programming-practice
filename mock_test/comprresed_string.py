a="a3b2c4"
result=""
digit=0
char=""
for i in a:
    if i.isdigit():
        digit=int(i)
        result+=char*digit
    else:
        char=i
print(result)
        