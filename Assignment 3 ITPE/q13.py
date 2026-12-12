# 13. Write a  program that keeps a number from the user and generates an integer between 1 and 7 and 
# displays the name of the weekday.
'''Test Data
Input number: 3
Expected Output :
Wednesday'''

number=int(input("input a number from 1 to 7"))
if number==1:
    print("Monday")
elif number==2:
    print("Tuesday")
elif number==3:
    print("wednesday")
elif number==4:
    print("thursday")
elif number==5:
    print("friday")
elif number==6:
    print("sturday")
else:
    print("invalid number")