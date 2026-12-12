l=[10,20,60,60,50,50,10,30]
largest=float("-inf")
sec_large=float("-inf")
for i in l:
    if i>largest:
        sec_large=largest
        largest=i
    elif i>sec_large and i<largest:
        sec_large=i

print(sec_large)