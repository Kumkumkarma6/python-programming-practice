#Q.2 Find minimum and maximum element in array
a=[2,4,7,3,9,1,5]
min=a[0]
max=a[0]

for i in range(1,len(a)):
    if a[i]<min:
        min=a[i]
    elif a[i]>max:
        max=a[i]
print(f"{max} and {min}")