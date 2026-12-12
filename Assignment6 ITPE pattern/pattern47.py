'''
        5
      4 4
    3 3 3
  2 2 2 2
1 1 1 1 1

'''
for i in range(1,6):
    for s in range(5-i):
        print(" ",end=" ")
    for j in range (1,i+1):
        print(6-i,end=" ")
    print()