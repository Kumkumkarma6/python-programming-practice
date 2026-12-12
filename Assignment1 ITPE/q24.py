#24. How many bricks each 25 cm long, 10 cm wide and 7.5 cm thick will be required for a wall 20 m long,
#  2 m high and 0.75 m thick? If bricks sell at $900 per thousand what will it cost to build the wall?

bricks_length=25/100
bricks_width=10/100
bricks_heigth=7.5/100

wall_length=20
wall_width=2
wall_heigth=0.75

volume_bricks=bricks_length*bricks_width*bricks_heigth
volume_wall= wall_length*wall_width*wall_heigth

num_of_bricks=volume_wall/volume_bricks
print(num_of_bricks)

# rate $900 per 1000 bricks 
cost= 16*900
print(f"cost:${cost}")



