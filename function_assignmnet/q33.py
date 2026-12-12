# 33. Check whether a string has balanced parentheses.[Stack]
#Example: "{[()]}" → True, "([)]" → False
def is_balanced(s):
    stack = []
    pairs = {
        ')': '(',
        ']': '[',
        '}': '{'
    }
    for char in s:
        if char in "([{":
            stack.append(char)

        elif char in ")]}":
            if not stack:
                return False

            if stack[-1] == pairs[char]:
                stack.pop()
            else:
                return False
    return len(stack) == 0
print(is_balanced("{[()]}"))
print(is_balanced("([)]"))