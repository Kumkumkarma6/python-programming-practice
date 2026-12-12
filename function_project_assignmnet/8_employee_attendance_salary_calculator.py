'''
8. Employee Attendance and Salary Calculator
Intermediate
Concepts: Conditions, loops, functions, dictionaries
Requirements
 Enter employee details and days present.
 Calculate attendance percentage.
 Calculate salary based on days worked.
 Apply a bonus or deduction according to attendance rules.
 Generate an employee summary.

'''

def calculate_attendance(days_present, working_days):
    attendance = (days_present / working_days) * 100
    return attendance


def calculate_salary(days_present, per_day_salary):
    salary = days_present * per_day_salary
    return salary


def calculate_bonus(attendance):
    if attendance >= 95:
        return 1000
    elif attendance >= 75:
        return 0
    else:
        return -500


def display_summary(employee, attendance, salary, bonus):
    final_salary = salary + bonus

    print("\n===== EMPLOYEE SUMMARY =====")
    print("Employee Name:", employee["name"])
    print("Employee ID:", employee["id"])
    print("Days Present:", employee["days_present"])
    print("Attendance:", round(attendance, 2), "%")
    print("Basic Salary: ₹", salary)

    if bonus > 0:
        print("Bonus: ₹", bonus)
        print("Deduction: ₹ 0")
    elif bonus < 0:
        print("Bonus: ₹ 0")
        print("Deduction: ₹", abs(bonus))
    else:
        print("Bonus: ₹ 0")
        print("Deduction: ₹ 0")

    print("Final Salary: ₹", final_salary)


# Main program
print("===== EMPLOYEE ATTENDANCE CALCULATOR =====")

employee = {}

employee["name"] = input("Enter employee name: ")
employee["id"] = input("Enter employee ID: ")

working_days = int(input("Enter total working days: "))
employee["days_present"] = int(input("Enter days present: "))
per_day_salary = float(input("Enter per day salary: "))

days_present = employee["days_present"]

if working_days <= 0:
    print("Working days must be greater than zero.")

elif days_present < 0 or days_present > working_days:
    print("Invalid days present.")

elif per_day_salary < 0:
    print("Salary cannot be negative.")

else:
    attendance = calculate_attendance(days_present, working_days)

    salary = calculate_salary(days_present, per_day_salary)

    bonus = calculate_bonus(attendance)

    display_summary(employee, attendance, salary, bonus)


