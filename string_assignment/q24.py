# 24. Reverse every word without changing the word order.
#Example: "Python is easy" → "nohtyP si ysae"
text = "Python is easy"
words = text.split()
result = []
for word in words:
    result.append(word[::-1])
output = " ".join(result)
print(output)



