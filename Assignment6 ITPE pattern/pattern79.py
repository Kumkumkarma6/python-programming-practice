'''
         1
       1 2
     1 2 3
   1 2 3 4
     1 2 3
       1 2
         1
'''
for i in range(1,5):
    for _ in range(4-i):
        print(" ",end="")

    for j in range(1,i+1):
        print(j,end="")
    print()


for i in range(3,0,-1):
    for _ in range(4-i):
            print(" ",end="")
    for j in range(1,i+1):
        print(j,end="")
    print()
