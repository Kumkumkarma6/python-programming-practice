# 33. Check whether a string has balanced parentheses.[Stack]
#Example: "{[()]}" → True, "([)]" → False
a="{[()]}"
stack=[]
is_balanced=True
for bracket in a:
    if bracket=="(" or  bracket=="{" or  bracket=="[":
        stack.append(bracket)
    else:
        if len(stack)==0:
            is_balanced=False
            break
        ch=stack.pop()
        if (
            (bracket==")" and ch!="(") or
            (bracket=="}" and ch!="{")or
            (bracket=="]" and ch!="[")
        ):
            is_balanced=False
if is_balanced and len(stack)==0:
    print(True)
else:
    print(False)