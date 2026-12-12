'''

16. Write a python  program to input marks of five subjects Physics, Chemistry, Biology, Mathematics and Computer. 
         Calculate percentage and grade according to following: 
	Percentage >= 90% : Grade A 
	Percentage >= 80% : Grade B 
	Percentage >= 70% : Grade C 
	Percentage >= 60% : Grade D 
	Percentage >= 40% : Grade E 
	Percentage < 40% : Grade F
'''
physics=int(input("enter the marks"))
chemistry=int(input("enter the marks"))
biology=int(input("enter the marks"))
mathematics=int(input("enter the marks"))
computer=int(input("enter the marks"))

total_marks= physics+chemistry+biology+mathematics+computer
percent=total_marks/5

if percent>=90:
    print("Grade A")
elif percent >=80 and percent<90:
    print("Grade B")
elif percent >=70 and percent<80:
    print("Grade C")
elif percent >=60 and percent<70:
    print("Grade D")
elif percent >=40 and percent<60:
    print("Grade E")
else:
    print("Grade F")