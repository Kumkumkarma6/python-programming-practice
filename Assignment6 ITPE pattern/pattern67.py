'''

    1
   1 1
  1 2 1
 1 3 3 1
1 4 6 4 1
sqare of 11
'''
for i in range(1,6):
    for s in range(5-i):
        print(" ",end=" ")
    c=1
    for j in range(1,i+1):
            print(c,end=" ")
            c=c*(i-j)//j
    print()
