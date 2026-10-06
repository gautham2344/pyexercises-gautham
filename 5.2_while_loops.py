"""Exercise 5.2 — Repeating until something changes

WHAT THE PROGRAM MUST DO
    Keep asking the user something until a condition you define is met, then display a
    summary of what happened during the loop.

ANSWER THESE FIRST, in comments at the top of your file
    1. What goes in?
    2. What happens to it?
    3. What comes out?
    4. What is your stop condition, what is your maximum number of attempts, and what
       does your summary contain?

WHAT THE AI CANNOT KNOW
    Your stop condition and your safety limit. An assistant asked for a while loop will
    write one that can run for ever if the user never gives the expected answer. Decide
    how many attempts you allow, and what your program does when that limit is reached.

    Accepting "Yes", "yes" and " yes " as the same answer is your decision too. Make it
    and write it down.

CHECK IT YOURSELF
    Run it and never give the expected answer. If your program is still running after
    your stated maximum, it is wrong. Then run it and answer with capitals and extra
    spaces.

DELIVERABLE
    This file, with your comments and your code.
"""

# 1. In: The user enters an answer.
# 2. Process: The program keeps asking the user until they enter "yes" or the maximum number of attempts is reached.
# 3. Out:The program displays a summary of how many attempts were made.
# 4. My stop condition, my attempt limit, my summary :The loop stops when the user enters "yes".
# The maximum number of attempts is 5.
# The summary shows how many attempts were made.


# Your code below
count = 0
answer = ""

# Keep asking until the user says yes or 5 attempts are reached

while count < 5 and answer != "yes":
    answer = input("Do you want to continue? ")

    answer = answer.strip().lower()

    count += 1

# Show the number of attempts made

print("You made", count, "attempts.")

# Check why the loop stopped

if answer == "yes":
    print("You entered yes. The loop stopped.")
else:
    print("You reached the maximum number of attempts.")