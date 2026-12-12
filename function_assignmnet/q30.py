# 30. Find the longest common prefix among a list of strings.
#Example: ["flower", "flow", "flight"] → "fl
def prefix(s):
    s= ["flower", "flow", "flight"]
    result=""
    base=s[0]
    for i  in range(len(base)):
        for j in (s[1:]):
            if i>=len(j) or base[i]!=j[i]:
                 break
        else:
            result+=base[i]
    print(result)
prefix(["flower", "flow", "flight"] )
