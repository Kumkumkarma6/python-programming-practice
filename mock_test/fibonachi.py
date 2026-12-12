# Input: 7
#Output: 0 1 1 2 3 5 8
n=int(input("enter the num"))
a=0
b=1
for i in range(n):
    print(a,end=" ")
    c=a+b
    a=b
    b=c


def fibonachi(n):
    if n==0:
        return 1
    elif n==1:
        return 1
    return fibonachi(n-1)+fibonachi(n-1)
for i in range(6):
    print(fibonachi(i),end="")
