'''
A
B C D
E F G H I
J K L M N O P
'''
n=65
for i in range(1,5):
    for j in range(1,2*i):
        print(chr(n),end=" ")
        n+=1
    print()

