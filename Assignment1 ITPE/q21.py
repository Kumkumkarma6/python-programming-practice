# 21. A brick measures 15 cm in length, 8 cm in breadth and 5 cm in height. How many bricks will be 
# used to make a wall of length 15 m, breadth 10 m and height 8 metres?

length_brick=15
breadth_brick=8
height_brick=5

length_wall=15*100
breadth_wall=10*100
height_wall=8*100

brick_volum= length_brick*breadth_brick*height_brick
wall_vloum=height_wall*breadth_wall*height_wall
num_of_breaks=wall_vloum/brick_volum
print(f"number of bricks :{num_of_breaks}")


