"""Exercise 3.1 — Odd or even (homework)

WHAT THE PROGRAM MUST DO
    Ask the user for a number N, then say for every number from 1 to N whether it is
    odd or even.

ANSWER THESE FIRST, in comments at the top of your file
    1. What goes in?
    2. What happens to it?
    3. What comes out?
    4. What should happen if the user types 0, a negative number, or 5000?
       Decide the three behaviours before writing anything.

WHAT THE AI CANNOT KNOW
    Your three decisions. An assistant asked for "odd or even from 1 to N" will produce
    a program that behaves absurdly on 0 and on -4, and will happily print five thousand
    lines. Those are your calls, not its.

CHECK IT YOURSELF
    Run it with 6. You should see three odd and three even. Count them.
    Then run it with your three edge cases and confirm each does what you decided.

DELIVERABLE
    This file, with your comments and your code.
"""

# 1. In: A number N entered by the user
# 2. Process:The program checks every number from 1 to N and checks if it is odd or even
# 3. Out:Each number is displayed as odd or even
# 4. What happens on 0, on a negative number, on a very large number:
# zero: Ask the user to enter a number greater than 0
# Negative number: Ask the user to enter a positive number.
# Very large number: Say the number is too large and do not print the results.


# Your code below
number = int(input("Enter a number: "))

if number <= 0:
# Check if the number is 0 or negative

    print("Please enter a number greater than 0.")
elif number >= 5000:
# Check if the number is too large

    print("The number is too large.")
else:
# Go through every number from 1 up to the number entered

    for i in range(1, number + 1):
# Check if the number can be divided by 2 with no remainder
        if i % 2 == 0:
            print(i, "is even")
        else:
# If there is a remainder, the number is odd
            print(i, "is odd")