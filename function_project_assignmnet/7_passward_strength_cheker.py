'''
7. Password Strength Checker
Intermediate
Concepts: Conditions, loops, functions, strings
Requirements
 Accept a password from the user.
 Check its length.
 Check for uppercase and lowercase letters.
 Check for digits and special characters.
 Classify it as weak, medium, or strong according to your defined rules.
Bonus: Display suggestions to improve a weak password.


'''
password=input("enter password")
upper_count=0
lower_count=0
digit_count=0
special_char_count=0
space_count=0
for ch in password:
    if ord(ch)>=65 and ord(ch)<=90:
        upper_count+=1
    elif ord(ch)>=97 and ord(ch)<=122:
        lower_count+=1
    elif ord(ch)>=48 and ord(ch)<=57:
        digit_count+=1
    elif ch==" ":
        space_count=0
    else:
        special_char_count+=1
if upper_count>=1 and lower_count>=0 and digit_count>=4 and special_char_count>=1 and space_count==0:
    print("its strong passward")
elif upper_count>=1 and lower_count>=0 and digit_count>=1 and special_char_count>=1:
    print("its medium passward")
else:
    print("its weak passward")
