# 7. Convert lowercase characters to uppercase without using upper().
#s = "inDor434e"  => "INDOR434E"
def upper_con(s):

    for i in s:
       if ord(i)>=97 and ord(i)<=122:
          print(chr(ord(i)-32),end="")
       else:
          print(i,end="")
upper_con("inDor434e")


