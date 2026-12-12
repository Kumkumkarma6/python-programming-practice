l=[1,2,3,4,5,6,7]
def even(n):
    return n%2==0
result=list(filter(even,l))
print(result)