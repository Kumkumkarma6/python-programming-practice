'''
Simple Calculator — match-case

Write a Python program that accepts:

Two numbers
An operator (+, -, *, /, %)

Use match-case to perform the selected operation.

The program should also handle division by zero.

Example:

Enter first number: 20
Enter second number: 5
Enter operator: /

Result: 4.0

For an invalid operator:

Invalid operator

'''
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
operator = input("Enter operator (+, -, *, /, %): ")

match operator:
    case '+': result = num1 + num2
    case '-': result = num1 - num2
    case '*':result = num1 * num2
    case '/':
        if num2 != 0:
            result = num1 / num2
        else:
            result = None
    case '%':result = num1 % num2
    case _:
        print("Invalid operator")
        result = None

if result is not None:
    print(f"Result: {result}")