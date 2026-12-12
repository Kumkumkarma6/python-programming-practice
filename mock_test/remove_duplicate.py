students={
    "rahul" : 85,
    "Aman" : 32,
    "kumkum": 90,
    "priya" : 45
}
max_mark=float("-inf")
for k,v in students.items():
    print(k,v)
    if v<40:
        print("fail")
    elif v>max_mark:
        max_mark=v
total=0
for v in students.values():
    total+=v
avg=total//len(students)
students["neha"]=75
students["Aman"]=55
print(students)
print(max_mark)
print(avg)