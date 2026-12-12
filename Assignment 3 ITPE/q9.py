# Write a program to check whether a entered character is lowercase ( a to z ) or uppercase ( A to Z ).

character= input("enter a character")

if character >= 'a' and character <= 'z':
    print("character  is in lowercase")
elif character >= 'A' and character <= 'Z':
    print("character is in uppercase")
else:
    print("not a character value")