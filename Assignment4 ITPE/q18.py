#  18) 1	2	2	4	8	32	…… n terms

n = int(input("Enter n: "))

term = 1
i = 1

while i <= n:
    print(term, end=" ")
    term = term * (i if i % 2 == 0 else 1)
    i = i + 1