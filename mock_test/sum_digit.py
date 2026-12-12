def digit_sum(n):
    if n==0:
        return 0
    return n%10+digit_sum(n//10)
result=digit_sum(1234)
print(result)