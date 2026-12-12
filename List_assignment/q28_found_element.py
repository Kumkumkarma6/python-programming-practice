#  P is one-dimensional array of integers. Write a Java program search for a data VAL from P.
#  If VAL is present in the array then “element found ” otherwise “element not found” should be displayed. 
p=[1,2,4,5,6,7,9]
target=int(input('enter the number'))
found=False
for i in range(len(p)):
        if i== target:
            found=True
            break
if found:
   print("elment found")
else:
    print("element not found")
