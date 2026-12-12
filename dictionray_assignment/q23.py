# Sort a dictionary by its values in ascending order.
d={"a":5,"b":4,"c":2,"d":1,"e":3}
result={}
while d:
    low=float("inf")
    low_key=None

    for k,v in d.items():
        if v<low:
            low=v
            low_key=k
    result[low_key]=low
    d.pop(low_key)
print(result)