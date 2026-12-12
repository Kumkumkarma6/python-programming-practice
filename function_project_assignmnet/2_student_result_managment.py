'''
2. Student Result Management System
Beginner
Concepts: Conditions, loops, functions
Requirements
 Input marks for five subjects.
 Calculate total, percentage, and grade.
 Check whether the student passed or failed.
 Validate that each mark is between 0 and 100.
 Create functions such as calculate_total(), calculate_percentage(),and  calculate_grade().
Bonus: Accept results for multiple students and calculate the class average.
'''
sub1=int(input("enter the marks of subject 1: "))
sub2=int(input("enter the marks of subject 2: "))
sub3=int(input("enter the marks of subjcet 3: "))
sub4=int(input("enter the marks of subject 4: "))
sub5=int(input("enter the marks of subject 5: "))
marks=[sub1,sub2,sub3,sub4,sub5]
valid=True
for mark  in marks:
    if mark<0 and mark>100:
        valid=False
        break

def calculate_total(s1,s2,s3,s4,s5):
    total=s1+s2+s3+s4+s5
    return total

def calculate_percentage(t1,n_sub):
    return (t1 / (n_sub * 100)) * 100

def calculate_grade(per):
    if per>=80:
        return "A grade"
    elif per>=60:
        return"B grade"
    elif per>=40:
        return "C grade"
    elif per>=30:
        return"D grade"
    else:
        return "No grade"

if not valid:
    print("please enter valid marks between 0 to 100")
else:
    total=calculate_total(sub1,sub2,sub3,sub4,sub5)s
    percentage=calculate_percentage(total,5)
    grade=calculate_grade(percentage)
    print(f"total marks you obtained :{total}")
    print(f"total percentage: {percentage}")
    print(f"grade : {grade}")
    if percentage>=30:
        print(f"your passed with {grade}")
    else:
        print("you are failed")
    
    
