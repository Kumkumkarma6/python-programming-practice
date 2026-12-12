# 12.A 4 digit number is entered through keyboard. Write a program to print a new number with digits
#  reversed as of orignal one. E.g.-
#INPUT : 1234        OUTPUT : 4321
#INPUT : 5982        OUTPUT : 2895 

number=int(input("enter an number"))
digit1=number%10
number=number//10

digit2=number%10
number=number//10

digit3=number%10
number=number//10

digit4=number%10
number=number//10

reverse= digit1*1000+digit2*100+digit3*10+digit4*1
print(f"reversed number : {reverse}")

