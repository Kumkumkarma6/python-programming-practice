'''
Student Result Management System
Topics: OOP + List + Dictionary + Functions + Conditional Statements

Problem statement:

Create a Student class with the following requirements:
1. Constructor should initialize student name and roll number.
2. Store marks of 5 subjects in a list.
3. Create a method calculate_total() to calculate total marks.
4. Create a method calculate_percentage() to calculate percentage.
5. Create a method display_result():
   - Percentage greater than or equal to 40 → Pass.
   - Otherwise → Fail.
6. Display student name, roll number, total marks, percentage and result.
7. Marks must be between 0 and 100.

'''
class Student:
    def __init__(self,name,roll_num):
        self.__name=name
        self.__roll_num=roll_num
        self.__marks=[]
    def add_marks(self):
        for i in range(5):
            while True:
               mark=int(input("enter the marks"))
               if 0 <= mark <= 100:
                   self.__marks.append(mark)
                   break
            
               else:
                print("invalid marks")


    def calculate_total(self):
        total=0
        for marks in self.__marks:
            total+=marks
        return total
    def calculate_percent(self):
        total=self.calculate_total()
        percent=total/5
        return percent
    def dispaly_result(self):
        percent=self.calculate_percent()
        if percent<40:
            print("fail")
        else:
            print("pass")
    def display(self):
        print(f"name : {self.__name}")
        print(f"roll num : {self.__roll_num}")
        print(f"marks : {self.__marks}")
        print(f"calculate total : {self.calculate_total()}")
        print(f"percent :{self.calculate_percent()}")
        print(f"---student details ----  ")
        print(self.dispaly_result())
s1=Student("kumkum",101)
s1.add_marks()
s1.calculate_total()
s1.calculate_percent()
s1.dispaly_result()
s1.display()




    
        
        

        
        

        

        