'''
Student Result Menu — match-case + loops + if-else

Write a menu-driven Python program for managing the result of N students.

The program should repeatedly display:

1. Enter student marks
2. Display average marks
3. Display highest marks
4. Display lowest marks
5. Display result
6. Exit

Use match-case for menu selection.

For each student, marks are entered for:

Python
Database
Programming

A student passes only if:

Marks in each subject >= 40
Overall percentage >= 50

For the Display Result option, print:

Student 1: Pass
Student 2: Fail
Student 3: Pass

The menu should continue until the user selects 6. Exit.

'''

sub1=int(input("python marks "))
sub2=int(input("database marks"))
sub3=int(input("programing marks"))
total=sub1+sub2+sub3
avg=total/3
highest=0
if sub1>sub2>sub3:
    highest=sub1
elif sub2>sub3:
    highest=sub2
else:
    highest=sub3
lowest=0
if sub1<sub2<sub3:
    lowest=sub1
elif sub2<sub3:
    lowest=sub2
else:
    lowest=sub3
    
if sub1>=40 and sub2>=40 and sub3>=40 and avg>=50:
    result="Pass"
else:
    result="Fail"

print(f"Total marks: {total}")
print(f"Average marks: {avg}")
print(f"Highest marks: {highest}")
print(f"Lowest marks: {lowest}")
print(f"Result: {result}")














