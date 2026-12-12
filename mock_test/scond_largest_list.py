# Find the second-largest element in a list
numbers = [12, 45, 7, 45, 30, 45, 30]
largest=float("-inf")
sec_largest= float("-inf")
for i in numbers:
    if i>largest:
        sec_largest=largest
        largest=i
    elif i<largest and i>sec_largest:
        sec_largest=i
        
print(sec_largest)