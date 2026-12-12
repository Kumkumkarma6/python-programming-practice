'''
14. Multiple Inheritance Example

Classes:

Father
Mother
Child(Father, Mother)

Access methods from both.

'''
class Father:
    def display_father_name(self,father_name):
        print(f"father name : {father_name}")
class Mother:
    def display_mother_name(self,mother_name):
        print(f"mother name : {mother_name}")
class Child(Father,Mother):
    def display_father_name(self,name):
        return super().display_father_name(name)
    def display_mother_name(self,name):
        return super().display_mother_name(name)
    def display_child_name(self,child_name):
        print("child name :",child_name)
c1=Child()
c1.display_father_name("bhagwan karma")
c1.display_mother_name("Alka karma")
c1.display_child_name("kumkum karma")

        

