'''

7. Hospital Patient Record System
Problem

Create a patient management system.

Requirements

Each patient should contain:

patient id
name
disease
doctor assigned
Functionalities
Display patient details
Change doctor
Count total patients admitted
Additional Task

Create patient from formatted string using class method.

'''
class Hospital:
    __count=0
    def __init__(self,id,name,disease,doctor_assign):
        Hospital.__count+=1
        self.__patient_id=id
        self.__name=name
        self.__disease=disease
        self.__doctor_assign=doctor_assign
    @classmethod
    def count_patients(cls):
        return cls.__count

    @classmethod
    def from_string(cls, data):
        id, name, diseases, doctor_assign = data.split(",")
        return cls(int(id), name, diseases, doctor_assign)
    def change_doctor(self):
        doctor=input("enter new doctor assign")
        self.__doctor_assign=doctor
        return self.__doctor_assign
    def display(self):
        print("---- patient details-----")
        print(f"patient id : {self.__patient_id}")
        print(f"patient name : {self.__name}")
        print(f"pateint diseases : {self.__disease}")
        print(f"doctor assign :{self.__doctor_assign}")
p1=Hospital(101,"seema","fever","dr sharma")
p2=Hospital(102,"rena","cold","dr gupta")
p3=Hospital.from_string("103, Rahul, Malaria, Dr Verma")
p1.display()
p2.change_doctor()
p2.display()
p3.display()
print(f" total patients admitted : {Hospital.count_patients()}")

    