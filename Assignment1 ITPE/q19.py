# A cube with an edge of 7 cm and a cuboid measuring 7 cm × 4 cm × 8 am are kept on a table.
#  Which shape has more volume?
cube_edge= 7
cuboid_length= 7
cuboid_breadth = 4
cuboid_height= 8
volume_cube= cube_edge** 3
volume_cuboid= cuboid_length*cuboid_breadth*cuboid_height
if volume_cube > volume_cuboid:
    print("cube has more volum")
else:
    print("cuboid has more volume")