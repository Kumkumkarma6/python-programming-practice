# 17) 1 	2	 4	 7	 11	 16 	…… n terms

n = int(input("Enter n: "))

term = 1
i = 1

while i <= n:
    print(term, end=" ")
    term = term + i
    i = i + 1