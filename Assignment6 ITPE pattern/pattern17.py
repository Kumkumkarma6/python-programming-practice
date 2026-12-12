'''
a
b c
d e f
g h i j
k l m n o



'''
num=97
for i  in range(1,6):
    for j in range(i):
        print(chr(num), end=" ")
        num+=1
    print()