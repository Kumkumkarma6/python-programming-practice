# 6. Remove a key from a dictionary using pop(). Handle the case where the
#key does not exist.
students={"name":"kumkum",
          "age":21,
          "marks":90}

key = input("enter the key")
if key in students:
     students.pop(key)
else:
     print("key not exists")

    

print(students)