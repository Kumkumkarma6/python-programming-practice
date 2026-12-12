'''Q2. String Anagram

Write a program to check whether two given strings are anagrams of each other.

Anagrams contain the same characters with the same frequency, but in a different order.
Input:
String 1: listen
String 2: silent

Output: Anagram'''

String1= "listen"
String2="silent"
d1={}
d2={}
if len(String1)!=len(String2):
    print("not anaagram")
else:
    for i in String1:
        if i in d1:
          d1[i]+=1
        else:
            d1[i]=1
    for i in String2:
        if i in d2:
           d2[i]+=1
        else:
           d2[i]=1
if d1==d2:
    print("Annagram")
else:
    print("Not annagram")

