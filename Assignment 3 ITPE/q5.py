# 5.Take input of age of 3 people by user and determine oldest and youngest among them.
people1=int(input("enter people 1 age :"))
people2=int(input("enter people 2 age :"))
people3=int(input("enter people 3 age :"))

if people1>=people2 and people1>=people3:
    print("people 1 is oldest")
elif people2>=people1 and people2>=people3:
    print("people 2 is oldest")
else:
    print("people 3 is oldest")

if people1<=people2 and people1<=people3:
    print("people 1 is youngest")
elif people2<=people1 and people2<=people3:
    print("people 2 is youngest")
else:
    print("people 3 is youngest")
