def longest_palindrome(s):
    longest = ""
    for i in range(len(s)):
        for j in range(i + 1, len(s) + 1):
            sub = s[i:j]

            if sub == sub[::-1]:
                if len(sub) > len(longest):
                    longest = sub
    return longest
s = "babad"
result = longest_palindrome(s)

print("Longest palindrome:", result)