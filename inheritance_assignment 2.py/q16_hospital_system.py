'''
16. Hospital Billing System
Problem Statement

Hospital charges differ by patient type.

Create:

abstract class Patient

Child:

GeneralPatient
ICUPatient
EmergencyPatient

'''
from abc import ABC,abstractmethod

class Patient(ABC):
    @abstractmethod
    def calculate_bill(self,days):
        pass
class GeneralPatient(Patient):
    def __init__(self,name):
        self.__name=name

    def calculate_bill(self,days):
        bill=days*500
        print("General Patient:",self.__name)
        print("Total Bill:",bill)
class ICUPatient(Patient):
    def __init__(self,name):
        self.__name=name

    def calculate_bill(self,days):
        bill=days*3000
        print("ICU Patient:",self.__name)
        print("Total Bill:",bill)
class EmergencyPatient(Patient):
    def __init__(self,name):
        self.__name=name

    def calculate_bill(self,days):
        bill=days*2000
        print("Emergency Patient:",self.__name)
        print("Total Bill:",bill)


general=GeneralPatient("Kumkum")
icu=ICUPatient("Riya")
emergency=EmergencyPatient("Priya")
days=3
general.calculate_bill(days)
icu.calculate_bill(days)
emergency.calculate_bill(days)