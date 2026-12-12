# 34. Write a python  program to implement linear search
a=[10,20,30,40,50]
target=int(input("enter the element"))
found=False
for i in range(len(a)):
    if a[i]== target:
        found=True
        print("elemnt found")
        break
if found==False:
    print("elemnt not found") 
