#  
#23. Find the number of cubical boxes of cubical side 3 cm which can be accommodated in carton of dimensions 15 cm × 9 cm × 12 cm.
carton_length=15
carton_breadth=9
carton_heigth=12
box_side=3
boxes= (carton_length//box_side)*(carton_breadth//box_side)*(carton_heigth//box_side)
print(f"number of boxes : {boxes}")

