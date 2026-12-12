'''
Number Analysis — Loop + if-else

Write a Python program that accepts a positive integer N and prints:

Sum of all digits
Number of digits
Largest digit
Smallest digit
Whether the number is a palindrome

Example:

Enter number: 12321

Sum of digits: 9
Number of digits: 5
Largest digit: 3
Smallest digit: 1
Palindrome: Yes

Restriction: Do not convert the number into a string.
'''
n = int(input("Enter number: "))
original= n
sum = 0
number_of_digit = 0
largest = 0
smallest = float("INF")

while n > 0:
    digit = n % 10
    sum += digit
    number_of_digit += 1
    if digit > largest:
        largest = digit
    elif digit < smallest:
        smallest = digit
    n //= 10

print(f"Sum  {sum}")
print(f"Number of digits: {number_of_digit}")
print(f"Largest  {largest}")
print(f"Smallest  {smallest}")

#  palindrome
rev=0
temp=n
while n > 0:
    digit = n % 10
    rev = rev * 10 + digit
    n //= 10

if n == rev:
    print("Palindrome Yes")
else:
    print("Palindrome No")