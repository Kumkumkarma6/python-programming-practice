# v Remove all spaces from a string. using funvtion
def remove_space():
   s="python is   programing  lanuage"
   l=list(s)
   for i in l.copy():
      if i == " ":
         l.remove(" ")
   return l

l=remove_space()
print("".join(l))


