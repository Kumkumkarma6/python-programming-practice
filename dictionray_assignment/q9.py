#Find the key associated with the largest value in a dictionary.

age={"a":90,"b":30,"c":100,"d":40,"e":50}
largest_val=float("-inf")
for k,v in age.items():
    if v>largest_val:
        largest_val=v
        largest_key=k
print(largest_key,largest_val)
    