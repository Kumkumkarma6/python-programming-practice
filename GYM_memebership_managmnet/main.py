from member import Member
from membership import Membership
from gym_manager import GymManager

gym=GymManager()

print("-----WELCOME TO FITTRACK----")

while True:
    print("\n1. Add Member")
    print("2. View Members")
    print("3. Search Member")
    print("4. Update Member")
    print("5. Delete Member")
    print("6. Add Membership Plan")
    print("7. View Membership Plans")
    print("8. Assign Membership Plan")
    print("9. Exit")

    choice=input("Enter your choice: ")

    if choice=="1":
        member_id=input("Enter Member ID: ")
        name=input("Enter Name: ")
        age=int(input("Enter Age: "))
        gender=input("Enter Gender: ")

        member=Member(member_id,name,age,gender)
        gym.add_member(member)

    elif choice=="2":
        gym.view_members()

    elif choice=="3":
        member_id=input("Enter Member ID: ")
        gym.search_member(member_id)

    elif choice=="4":
        member_id=input("Enter Member ID: ")
        gym.update_member(member_id)

    elif choice=="5":
        member_id=input("Enter Member ID: ")
        gym.delete_member(member_id)

    elif choice=="6":
        plan_id=input("Enter Plan ID: ")
        plan_name=input("Enter Plan Name: ")
        duration=int(input("Enter Duration: "))
        fees=float(input("Enter Fees: "))

        membership=Membership(plan_id,plan_name,duration,fees)
        gym.add_plan(membership)

    elif choice=="7":
        gym.view_plans()

    elif choice=="8":
        member_id=input("Enter Member ID: ")
        plan_id=input("Enter Plan ID: ")
        gym.assign_plan(member_id,plan_id)

    elif choice=="9":
        print("Thank you for using FITTRACK!")
        break

    else:
        print("Invalid choice.")


