'''
l = [10, 20, 60, 50, 10, 30, 40]

'''
l = [10, 20, 60, 50, 10, 30, 40]
largest=float("-inf")
sec_large=float("-inf")
thid_large=float("-inf")
for i in l:
    if i>largest:
        sec_large=largest
        thid_large=sec_large
        largest=i
    elif i>sec_large and i<largest:
    
        thid_large=sec_large
        sec_large=i
    elif i>thid_large and i<sec_large:
        thid_large=i

print(thid_large)
