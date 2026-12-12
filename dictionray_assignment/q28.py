# . Create a new dictionary containing only entries whose values are greater
#than or equal to a given threshold. Do not modify the dictionary while
#iterating over it.
marks = {
    "Aman": 75,
    "Riya": 45,
    "Rahul": 90,
    "Neha": 60
}
threshold = 60
result = {}
for key, value in marks.items():
    if value >= threshold:
        result[key] = value

print(result)