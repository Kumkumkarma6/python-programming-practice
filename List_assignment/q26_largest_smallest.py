# Write a Java program to find the largest and smallest element of an array.
a=[1,2,3,6,7,9,8,4]
largest=a[0]
smallest=a[0]
for i in a:
    if i>largest:
        largest=i
    if i<smallest:
        smallest=i
print(largest)
print(smallest)