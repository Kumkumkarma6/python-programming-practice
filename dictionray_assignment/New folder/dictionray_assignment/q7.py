#  Find the number of key-value pairs in a dictionary without using len().
students={"name":"kumkum",
          "age":21,
          "marks":90,
          "city":"khargone"}
count=0
for k,v in students.items():
    if k in students:
        count+=1
print(count)