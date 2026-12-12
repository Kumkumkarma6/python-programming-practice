# Find the first repeating element in array of integers
#a=[1,2,3,4,5,1]
a=[2,3,4,5,3]
found=False
for i in range(len(a)-1,):
    for j in range(i+1,len(a)):
        if a[i]==a[j]:
            print(a[i])
            found= True
            break
    if found:
        break
