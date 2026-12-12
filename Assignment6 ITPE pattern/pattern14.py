'''
a
a b
a b c
a b c d
a b c d e


'''
for i in range(1,6):
    for j in range(i):
        print(chr(97+j), end=" ")
    print()