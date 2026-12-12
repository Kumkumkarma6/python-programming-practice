# 11. Count how many times a particular character occurs. 
s="kumkum karma"
target=input("enter the particular char")
count=0
for ch in s:
    if ch == target:
        count+=1
print(count)


    