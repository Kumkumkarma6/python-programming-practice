def check_vowel_cons(s):
    vowel="aeiou"
    vol_count=0
    cons_count=0
    for i in s.lower():
        if i.isalpha():
            if i in vowel:
                vol_count+=1
            else:
                cons_count+=1
    return vol_count,cons_count
s="kumkum"
vol,cons=check_vowel_cons(s)
print(vol)
print(cons)