# Calculate the sum of all numeric values in a dictionary
age={"a":20,"b":30,"c":10,"d":40,"e":50}
total=0
for v in age.values():
    total+=v
print(total)