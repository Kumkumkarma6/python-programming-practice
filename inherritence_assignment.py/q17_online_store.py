'''
17. Online Course Platform
Course
ProgrammingCourse
PythonCourse
Add certification system.

'''
class Course:
    def __init__(self,course_id ,course_name,duration,course_fee):
        self.__course_id=course_id
        self.__course_name=course_name
        self.__duration=duration
        self.__course_fee=course_fee
    def display_details(self):
        print(f"course_id : {self.__course_id}")
        print(f"course name : {self.__course_name}")
        print(f"duration : {self.__duration}")
        print(f"course fee : {self.__course_fee}")
class Programming(Course):
    def __init__(self, course_id, course_name, duration, course_fee,programing_language,):
        super().__init__(course_id, course_name, duration, course_fee)
        self.__programing_language=programing_language
    def display_details(self):
        print("programing language : ",self.__programing_language)
        return super().display_details()
class Python(Programming):
        def __init__(self, course_id, course_name, duration, course_fee, programing_language,total_assigmnet,completed_assignment):
             super().__init__(course_id, course_name, duration, course_fee, programing_language)
             self.__total_assignment=total_assigmnet
             self.__completed_assignment=completed_assignment
        def display_details(self):
                print(F"total assigmnet : {self.__total_assignment}")
                print(f"completeed assognment : {self.__completed_assignment}")
                return super().display_details()
        def get_assignment_percentage(self):
            if self.__total_assignment <= 0:
               return 0
            return (self.__completed_assignment / self.__total_assignment) * 100
class Certificate:
    def __init__(self, student_name, score, course):
        self.__student_name = student_name
        self.__score = score
        self.__course = course
        self.__issued = False
    def issue_certificate(self):
        if self.__issued:
            print("Certificate already issued")
        elif self.__course.get_assignment_percentage() >= 80 and self.__score >= 60:
            self.__issued = True
            print("Certificate issued successfully")
        else:
            print("Certificate not issued")
    def display(self):
        print("Student:", self.__student_name)
        print("Score:", self.__score)
        print("Status:", "Issued" if self.__issued else "Not Issued")


python = Python(101, "Python", "3 Months", 5000,
                      "Python", 10, 8)
python.display_details()
c1 = Certificate("Riya", 75, python)
c1.issue_certificate()
c1.display()
         
    




