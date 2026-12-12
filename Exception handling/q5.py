# e: ValueError
try:
   age=int(input("enter age"))
  # age=int(age)
   if age>=18:
      print("elegible for vote")
   else:
      print("not elegible ")
except ValueError as e:
   print(e)
except Exception as e:
   print(e)
    

