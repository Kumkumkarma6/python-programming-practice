'''
6. Hospital Management
Parent:
HospitalStaff
Child:
Doctor
Nurse
Receptionist
Implement duties().

'''

class HospitalStaff:
    def duties(self):
        pass
class Doctor(HospitalStaff):
    def duties(self):
       print("doctor duties :  check patient")
class Nurse(HospitalStaff):
    def duties(self):
        print("nurse duties : assist doctor")
class receptionist(HospitalStaff):
    def duties(self):
        print("receptionist duties :  check patient detils")
r1=receptionist()
r1.duties()
d1=Doctor()
d1.duties()
n1=Nurse()
n1.duties()

         
