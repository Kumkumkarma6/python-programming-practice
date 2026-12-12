''' 
7. A student will not be allowed to sit in exam if his/her attendence is less than 75%.
Take following input from user
Number of classes held
Number of classes attended.
And print
percentage of class attended
Is student is allowed to sit in exam or not.'''

Number_of_classes= int(input("enter the number of clases held :"))
classes_attended=int(input("enter the number of classes attended "))

percentage_of_attendence= classes_attended *100/Number_of_classes
print(percentage_of_attendence)

if percentage_of_attendence >= 75:
    print("student is allowed to sit in exam ")
else:
    print("student is  not allowed to sit in exam")

