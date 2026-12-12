# Count the number of words in a sentence.
s="honesty is the best policy"
'''s=s.split()
l=len(s)
print(l)'''
word=1
for ch in s:
    if ch==" ":
     word+=1
print(word)