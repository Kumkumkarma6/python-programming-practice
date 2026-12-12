# 28. Check whether one string is a rotation of another.
#Example: "abcd" and "cdab" → True  
def check_rotation(s,s1)  :  
    s=  "abcd"
    s1=  "cdab"
    found=False
    l=list(s)
    for i in range(len(l)):
        last=l[-1]
        for j in range(len(l)-1,0,-1):
           l[j]=l[j-1]
        l[0]=last
        res="".join(l)

        if res==s1:
          found=True
          break
    return(found)
x=(check_rotation("abcd","cdab"))
print(x)




