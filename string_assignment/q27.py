# 27. Find all duplicate characters and their frequencies.
text = "programming"
freq = {}
for char in text:
    if char in freq:
        freq[char] += 1
    else:
        freq[char] = 1
for char, count in freq.items():
    if count > 1:
        print(char, ":", count)

