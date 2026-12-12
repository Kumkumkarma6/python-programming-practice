# Find occurance of an integer number in array.
a=[1,2,4,6,7,2,2,9,2,3]
target=int(input("enter the number"))
count=0
for i in range(len(a)):
    if a[i]==target:
        count+=1
print(count)