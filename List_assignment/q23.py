#  Write a python program to find the sum and average of one dimensional integer array. 
a=[10,20,30,40,50]
total=0
for i in range(len(a)):
    total+=a[i]
average=total/len(a)
print(f"sum: {total}")
print(f"average: {average}")