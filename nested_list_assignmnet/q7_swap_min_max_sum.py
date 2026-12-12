a = [[1, 2, 3, 4],
     [5, 6, 8, 9],
     [2, 6, 7, 8]]

min_sum = float("inf")
max_sum = float("-inf")
min_row = None
max_row = None

for i in range(len(a)):
    s = 0

    for j in range(len(a[i])):
        s += a[i][j]

    if s < min_sum:
        min_sum = s
        min_row = i

    if s > max_sum:
        max_sum = s
        max_row = i

# Swap the rows with minimum and maximum sums
a[max_row], a[min_row] = a[min_row], a[max_row]

print(a)