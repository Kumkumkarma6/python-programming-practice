# 12. Check whether two strings are equal without using == for the complete strings.
def check_equal(s1,s2):
    if len(s1)!=len(s2):
        print("not equal")
    else:
        for i in range(len(s1)):
            if ord(s1[i])-ord(s2[i]):
                print("not equal")
                break
        else:
            print("equal")
            
check_equal("kumkum","kumkum")
check_equal("kumkum","karma")


