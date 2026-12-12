'''
32. Find the longest palindromic substring.
Example: "babad" → "bab" or "aba"
'''
a = "babad"
longest = ""
for i in range(len(a)):
    for j in range(i + 1, len(a) + 1):
        sub = a[i:j]
        if sub == sub[::-1]:
            if len(sub) > len(longest):
                longest = sub
print(longest)