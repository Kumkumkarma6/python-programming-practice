#14. Copy a dictionary into another dictionary. Explain whether changing a
#nested object in the copy can affect the original.
#

s1={"a":20,"b":[1,2,3,4,5],"c":10,"d":40,"e":50}
s2={}
s2=s1.copy()
s2["a"]=90
s1["b"]=[5,4,3]
print(s1["b"])
print(s2["b"])

