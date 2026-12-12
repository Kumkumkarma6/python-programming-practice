# 	Access a missing dictionary key	KeyError
try:
   d={1:"A",2:"B",3:"C",4:"D"}
   print(d[5])
except KeyError as e:
   print(f"{e} not available")
else:
   print("run succesfully")
