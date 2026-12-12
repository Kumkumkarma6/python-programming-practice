# 45. Find the sum of 28 terms of an Arithmetic Progression -21 -18 -15 -12 . . . . .

first_term = -21
diffrence= 3
nth_term = 28
ap = first_term+ (nth_term - 1) * diffrence
sum_ap = (nth_term / 2) * (first_term + ap)

print("28th term =", ap)
print("Sum of 28 terms =", sum_ap)