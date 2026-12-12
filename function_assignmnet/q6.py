# Find the length of a string without using len().using function
def len_str(s):
    count=0
    for i in s:
        count+=1
    return count
x=len_str("kumkumkarma")
print(x)
