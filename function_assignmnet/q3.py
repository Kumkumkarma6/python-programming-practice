# Count the number of vowels and consonants in a string.
s="kumkum"

def count_vowel_consonent(s):
    vowel="aeiouAEIOU"
    vol_count=0
    cons_count=0
    for i in s:
        if i in vowel:
          vol_count+=1
        else:
           cons_count+=1
    print(vol_count)
    print(cons_count)

count_vowel_consonent(s)



