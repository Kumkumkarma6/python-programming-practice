# 12. Check whether two strings are equal without using == for the complete strings.
s1="kumkum"
s2="kumkum"
if len(s1)!=len(s2):
    print("string not equal")
else:
    for i in range(len(s1)):
        if ord(s1[i])-ord(s2[i]):
            print("not equal")
            break
    else:
        print("equals")

