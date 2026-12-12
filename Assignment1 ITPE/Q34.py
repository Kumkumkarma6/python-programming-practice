# 34. A wooded area is in the shape of a a trapezoid whose bases measure 128 m and 92 m and its height is 40 m.
#  A 4 m wide walkway is constructed which runs perpendicular to the two bases.
#  Calculate the area of the wooded area after the addition of the walkway.
base1 = 128
base2 = 92
height = 40
walkway_width = 4


trapezoid_area = 0.5 * (base1 + base2) * height

walkway_area = walkway_width * height


total_area = trapezoid_area + walkway_area

print(f"The total area of the wooded area after adding the walkway is: {total_area} sqr meters.")