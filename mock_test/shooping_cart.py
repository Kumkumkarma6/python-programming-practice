employee_ids = [101, 102, 103, 101, 104, 102, 105, 103, 106, 105]
s=set(employee_ids)
print(s)
print(len(s))
for i in s:
    if i==104:
        print("104 present")
    elif i==101:
        print("present")
li=list(s)