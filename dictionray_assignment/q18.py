# Find the first non-repeating character in a string using a dictionary.
s="kumkuma"

result={}
for i in s:
    if i in result:
        result[i]+=1      
    else:
        result[i]=1
              
print(result) 
for i in result :
    if result[i]==1:
        print(i)


    
