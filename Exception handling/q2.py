# Access an invalid list index	IndexError
try:
    a=[1,3,4,5,6,7]
    for i in range(len(a)+1):
        print(a[i])
except IndexError as e:
    print(f"{e}")
else:
    print("code run succesfully")

