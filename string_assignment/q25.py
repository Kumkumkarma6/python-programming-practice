# 25. Check whether a string contains only digits without using isdigit().
s = "123k4"
found = True

for i in s:
    if ord(i) < 48 or ord(i) > 57:
        found = False
        break

print(found) 
