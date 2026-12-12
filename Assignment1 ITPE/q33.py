# 
#33. A rectangular garden has dimensions of 30 m by 20 m and is divided in to 4 parts by two pathways that run perpendicular
#  from its sides. One pathway has a width of 3 m and the other, 4 m. Calculate the total usable area of the garden.
length = 30
width = 20
pathway1_width = 3
pathway2_width = 4

total_area = length * width


pathway1_area = pathway1_width * width
pathway2_area = pathway2_width * length

usable_area = total_area - pathway1_area - pathway2_area + (pathway1_width * pathway2_width)  

print("The total usable area of the garden is:", usable_area, "square meters.")
