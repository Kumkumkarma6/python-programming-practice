# 16) …... -6	-3	0	3	6	9	……. n terms [where n is even]

n = int(input("Enter n: "))

term = -3 * (n // 2)
i = 1

while i <= n:
    print(term, end=" ")
    term = term + 3
    i = i + 1