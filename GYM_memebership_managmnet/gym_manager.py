
from file_handler import Filehandler

class GymManager:

    def __init__(self):
        self.__members=Filehandler.load_data("member.json")
        self.__plans=Filehandler.load_data("plans.json")

    def add_member(self,member):
        member_data=member.get_member_details()

        for exist_member in self.__members:
            if exist_member["member_id"]==member_data["member_id"]:
                print("Member already exists.")
                return False

        self.__members.append(member_data)
        Filehandler.save_data("member.json",self.__members)

        print("Member added successfully.")
        return True

    def view_member(self):
        if not self.__members:
            print("No member found.")
            return

        print("------ MEMBER DETAILS ------")

        for member in self.__members:
            print("----------------------")
            print("Member ID:",member["member_id"])
            print("Name:",member["Name"])
            print("Age:",member["age"])
            print("Gender:",member["Gender"])

    def search_member(self,member_id):
        for member in self.__members:
            if member["member_id"]==member_id:
                print("----- MEMBER FOUND -----")
                print("Member ID:",member["member_id"])
                print("Name:",member["Name"])
                print("Age:",member["age"])
                print("Gender:",member["Gender"])
                return True

        print("Member not found.")
        return False

    def delete_member(self,member_id):
        for member in self.__members:
            if member["member_id"]==member_id:
                self.__members.remove(member)
                Filehandler.save_data("member.json",self.__members)
                print("Member deleted successfully.")
                return True

        print("Member not found.")
        return False

    def update_member(self,member_id):
        for member in self.__members:
            if member["member_id"]==member_id:
                print("1. Update Name")
                print("2. Update Age")
                print("3. Update Gender")

                choice=input("Enter your choice: ")

                if choice=="1":
                    member["Name"]=input("Enter new name: ")

                elif choice=="2":
                    member["age"]=int(input("Enter new age: "))

                elif choice=="3":
                    member["Gender"]=input("Enter new gender: ")

                else:
                    print("Invalid choice.")
                    return False

                Filehandler.save_data("member.json",self.__members)
                print("Member updated successfully.")
                return True

        print("Member not found.")
        return False

    def add_plan(self,membership):
        plan_data=membership.get_plan_details()

        for plan in self.__plans:
            if plan["plan_id"]==plan_data["plan_id"]:
                print("Plan already exists.")
                return False

        self.__plans.append(plan_data)
        Filehandler.save_data("plans.json",self.__plans)

        print("Plan added successfully.")
        return True

    def view_plans(self):
        if not self.__plans:
            print("No plans available.")
            return

        for plan in self.__plans:
            print("------------------")
            print("Plan ID:",plan["plan_id"])
            print("Plan Name:",plan["plan_name"])
            print("Duration:",plan["duration"],"months")
            print("Fees:",plan["fees"])

    def assign_plan(self,member_id,plan_id):
        for member in self.__members:
            if member["member_id"]==member_id:
                for plan in self.__plans:
                    if plan["plan_id"]==plan_id:
                        member["plan_id"]=plan_id
                        Filehandler.save_data("member.json",self.__members)
                        print("Plan assigned successfully.")
                        return True

        print("Member or plan not found.")
        return False







        
        
