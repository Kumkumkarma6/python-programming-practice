#  Find the kth largest and kth smallest element in array.
a=[2,1,4,5,6,9,8]
k=int(input("enter the number"))
for i in range(len(a)-1):
    for j in range(i+1,len(a)):
        if a[i]>a[j]:
            a[i],a[j]=a[j],a[i]
if k<len(a):
    print(f"kth smallest element : {a[k-1]}")
    print(f"kth largest lement : {a[-k]}")
