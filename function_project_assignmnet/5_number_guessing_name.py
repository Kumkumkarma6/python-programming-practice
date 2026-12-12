'''
5. Number Guessing Game
Beginner
Concepts: while, if-else, functions
Requirements
 Generate a random number from 1 to 100.
 Ask the player to guess the number.
 Display “Too high” or “Too low.”
 Limit the player to seven attempts.
 Display the final result.
Bonus: Add easy, medium, and hard difficulty levels with different attempt limits.




'''
import random

number = random.randint(1, 100)
print(number) 

level=input("choose level (easy/medium/hard)")
if level=="easy":
    max_attempts=10
elif level=="medium":
    max_attempts=7
elif level=="hard":
    max_attempts=3

attempts=0
won=False
while attempts<max_attempts:
    guess=int(input("guess the number between 0 to 100 : "))
    attempts+=1

    if guess == number:
       print("Correct guess")
       won=True
       break
    elif guess > number:
        print("Too high")
    else:
       print("Too low")

if won:
    print("you won")
else:
    print("you lose")
    print(f"the correct number was {number}")
