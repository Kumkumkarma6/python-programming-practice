# 26. Find the longest word in a sentence.
def longest_word(s):
    s1=s.split(" ")
    print(s1)
    maxlen=0
    for i in s1:
       if len(i)>maxlen:
           maxlen=len(i)
           max_word=i
    print(max_word,maxlen)
longest_word("python is easy ")


