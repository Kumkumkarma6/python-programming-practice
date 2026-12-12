# Count the number of words in a sentence. using function


s="python is programing language"
def count_word():
    str=s.split()
    count=0
    for i in str:
        count+=1
    return count
x=count_word()
print(x)




