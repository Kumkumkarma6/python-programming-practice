'''
17. Write a Python program to input basic salary of an employee and calculate its Gross salary according 
to following: Basic Salary <= 10000 : HRA = 20%, DA = 80% 
Basic Salary <= 20000 : HRA = 25%, DA = 90% 
Basic Salary > 20000 : HRA = 30%, DA = 95% '''

salary=int(input("enter your salary"))
if salary <= 10000:
    HRA=salary*20/100
    DA=salary*80/100
    gross_salary= salary+HRA+DA
    print(F"GROSS SALARY :{gross_salary}")

elif salary>10000 and salary<=20000:
    HRA=salary*25/100
    DA=salary*90/100
    gross_salary= salary+HRA+DA
    print(F"GROSS SALARY :{gross_salary}")

else:
    HRA=salary*30/100
    DA=salary*95/100
    gross_salary= salary+HRA+DA
    print(F"GROSS SALARY :{gross_salary}")
