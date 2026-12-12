# 26. How many bricks will be required to lay a path 120 m long and 2.4 m breadth if a brick is 24 cm long and 15 cm wide?

path_len=120*100
path_breadth= 2.4*100

brick_len=24
brick_width=15

area_path=path_len*path_breadth
area_brick=brick_len*brick_width

number_of_bricks=area_path/area_brick

print(f"number of bricks : {number_of_bricks}")