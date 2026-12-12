# 31. Find the longest substring without repeating characters.
#Example: "abcabcbb" → 3 ("abc")
def longest_unique_substring(s):
    longest = ""
    for i in range(len(s)):
        current = ""
        for j in range(i, len(s)):
            if s[j] in current:
                break
            current += s[j]
        if len(current) > len(longest):
            longest = current
    return longest
s = "abcabcbb"
result = longest_unique_substring(s)
print("Substring:", result)
print("Length:", len(result))