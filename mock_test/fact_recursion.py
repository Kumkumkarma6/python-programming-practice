# Print Fibonacci series using recursion.
# 1 2 3 5 8 13
def fibonachi(n):
    if n==0:
        return 1
    elif n==1:
        return 2
    return fibonachi(n-1)+fibonachi(n-2)
for i in range(6):
    print(fibonachi(i),end=" ")

