"""Exercise 4.0 — Working with a list

WHAT THE PROGRAM MUST DO
    Build a list of at least eight items, then display: the whole list, one item of your
    choice, the list sorted, and something computed from it.

ANSWER THESE FIRST, in comments at the top of your file
    1. What goes in?
    2. What happens to it?
    3. What comes out?
    4. What is your list about, and what did you compute from it? Why is that number
       interesting?

WHAT THE AI CANNOT KNOW
    The content of your list. It must come from your own field: marketing channels,
    campaign names, product references, cities you operate in, monthly budgets. Not
    fruit, not "item1, item2, item3".

    Keep this file. Exercise 5.1 and exercise 6.0 both reuse the list you build here.

CHECK IT YOURSELF
    If you computed an average, a total or a maximum, work it out by hand on three of
    your items first, then check your program agrees on those three.

DELIVERABLE
    This file, with your comments and your code.
"""

# 1. In:A list of eight numbers.
# 2. Process: The program displays the list, selects one number, sorts the list, and removes the last number.
# 3. Out:  The original list, one selected number, the sorted list, and the list after removing the last number.
# 4. What my list is about, and what I computed from it:
# My list is about eight numbers. I selected one number from the list, sorted the numbers, and removed the last number.

# Your code below
list1 = [5, 6, 7, 8, 1, 2, 3, 4]

print(list1)

num = list1[5]
print(num)

# Sorting the list
list1.sort()
print("The sorted list is:", list1)

# Computing the total
total = sum(list1)
print("The total is:", total)