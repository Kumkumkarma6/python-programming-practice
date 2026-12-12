'''
Requirements:
1. Saare employees ki ID, name aur salary display karo.
2. Sirf IT department ke employees display karo.
3. Salary ₹30,000 se zyada wale employees find karo.
4. Sabse highest salary wale employee ka naam find karo. max() use nahi karna.
5. Sabhi employees ki average salary calculate karo.
6. Employee ID 102 ki salary mein 5,000 increment karo.
7. Employee ID 106 ke naam se ek naya employee add karo:
   - Name: Karan
   - Salary: 28000
   - Department: Finance
'''
employees = {
    101: {"name": "Rahul", "salary": 25000, "department": "IT"},
    102: {"name": "Aman", "salary": 35000, "department": "HR"},
    103: {"name": "Priya", "salary": 45000, "department": "IT"},
    104: {"name": "Rohit", "salary": 30000, "department": "Sales"},
    105: {"name": "Neha", "salary": 50000, "department": "IT"}
}
max_sal=float("-inf")
for k,v  in employees.items():
    print(k,v)
    if v["department"]=="IT":
        print(v["name"])
    if v["salary"]>30000:
        print(k,v)
    if v["salary"]>max_sal:
        max_sal=v["salary"]
total=0
for v in employees.values():
    total+=v["salary"]
avg=total//len(employees)
for k,v in employees.items():
    if k==102:
        v["salary"]=v["salary"]+5000
employees[106]={"name": "karan", "salary": 28000, "department": "finance"}
print(max_sal)
print(avg)
print(employees[102])
print(employees)

    
    

