# 15. Shelly has a rectangular garden of length 22 m and breath 15 m. Her friend Rachel has a square garden of side 21 m. 
# Whose garden is bigger and by how much?

length_of_rectangle= 22
breadth_of_rectangle= 15
side_of_sqare= 21
area_of_rectangle= length_of_rectangle * breadth_of_rectangle
area_of_square= side_of_sqare**2
print(f"shelly area : {area_of_rectangle}")
print(f"Rachel area : {area_of_square}")

if (area_of_rectangle > area_of_square ):
    print("shelly area is bigger")
else:
    print("rachel area is bigger")
    
     
 