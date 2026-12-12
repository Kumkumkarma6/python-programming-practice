# 3. Check whether the key "age" exists in a dictionary.
students={"name":"kumkum",
          "age":21,
          "marks":90}
found=False
for k in students.keys():
    if k == "age":
        found=True
        break
print(found)