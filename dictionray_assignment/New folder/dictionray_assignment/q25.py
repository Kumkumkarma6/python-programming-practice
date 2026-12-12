#25. Given a nested dictionary of students and their subject marks, calculate
# each student's total marks and find the topper.
students={

    "s1":{"hindi":90,"english":75,"maths":91},
    "s2":{"hindi":80,"english":85,"maths":81},
    "s3":{"hindi":70,"english":65,"maths":71},
    "s4":{"hindi":80,"english":75,"maths":61},
}

result = {}


for key,value in students.items():
    sum=0
    for k1,v1 in value.items():
        sum = sum + v1
        result[key] = sum

high = float("-inf")
for key,value in result.items():
    if high<value:
        high = value
        topper = key

print(topper,high)



