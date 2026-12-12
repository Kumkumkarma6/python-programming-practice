# 26. Find the second-largest distinct value in a dictionary.
d={"a":5,"b":9,"c":6,"d":1,"e":3,"f":7,"g":7,"h":9}
high=float("-inf")
sec_high=float("-inf")
for v in d.values():
    if v>high:
        sec_high=high
        high=v
    elif v>high and v<sec_high:
        sec_high=v
print(sec_high)
