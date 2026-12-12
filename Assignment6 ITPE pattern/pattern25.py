'''
a 
b c
d   f
g     j
k l m n o


'''
num=97
for i in range(1,6):
    for j in range(1,i+1):
        if j==1 or i==5 or j==i:
            print(chr(num),end=" ")
            
            
        else:
            print(" ",end=" ")
        num+=1
    print()