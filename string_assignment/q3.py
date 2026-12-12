#  Count the number of vowels and consonants in a string.
s="kumkum"
l=list(s)
vowel="aeiouAEIOU"
vol_count=0
consonent=0
print(l)
for i in range(len(l)):
    if  l[i] in vowel:
      vol_count+=1
    else:
       consonent+=1
print(vol_count)
print(consonent)
