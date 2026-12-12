# 31. Find the longest substring without repeating characters.
#Example: "abcabcbb" → 3 ("abc")
a="abcabcbb"
max=0
for i in range(len(a)):
    my_set=set()
    for j in range(i,len(a)):
        if a[j] in my_set:
            break
        my_set.add(a[j])
        if (j-i+1)>max:
           max=j-i+1
print(max)
      
         
      