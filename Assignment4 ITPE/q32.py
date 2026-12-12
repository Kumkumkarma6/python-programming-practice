# 32) A	b	C	d	E	f	G	h	…… n terms 
n= int(input("enter the number"))
for i in range(n):  
      char=chr(65+i)
      if i%2==0:
            print(char.upper(),end=" ")
      else:
            print(char.lower(),end=" ")