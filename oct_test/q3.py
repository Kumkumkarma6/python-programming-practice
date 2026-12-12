'''
Q3. Lists — Second-Largest Distinct Element (5 Marks)

Given a list of integers, find the second-largest distinct element without using sort(), 
sorted(), or max().

numbers = [12, 45, 7, 45, 30, 22, 30]

Expected output: 30


'''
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

    
