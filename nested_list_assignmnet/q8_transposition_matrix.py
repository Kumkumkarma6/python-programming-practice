a = [
    [1, 2, 3, 4],
    [5, 6, 8, 9],
    [2, 6, 7, 8]
]

for i in range(len(a[0])):
    for j in range(len(a)):
        print(a[j][i], end=" ")
    print()