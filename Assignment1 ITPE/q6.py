#Find the area of a triangle, sides of which are 10 cm and 9 cm and the perimeter 36 cm.
side1=10
side2=9
perimeter=36
side3=perimeter-side1-side2
s=perimeter/2
area=(s*(s-side1)*(s-side2)*(s-side3))**0.5
print(f"area = {area}")