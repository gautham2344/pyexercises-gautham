"""Exercise 4.1 — Reordering without losing the original (homework)

WHAT THE PROGRAM MUST DO
    Starting from the list you built in exercise 4.0, display it in four different
    orders, and prove at the end that the original list has not been damaged.

ANSWER THESE FIRST, in comments at the top of your file
    1. What goes in?
    2. What happens to it?
    3. What comes out?
    4. Which four orders did you choose, and in which of them is your original list
       modified rather than copied?

WHAT THE AI CANNOT KNOW
    That your original must survive. Some ways of reordering a list change it in place,
    others return a new one. Find out which is which, and say so in your comments.
    That distinction is the entire exercise.

CHECK IT YOURSELF
    The last line of your program must display the original list. Compare it, item by
    item, with what you wrote in 4.0. If it has moved, your program is wrong even
    though it ran.

DELIVERABLE
    This file, with your comments and your code.
"""

# 1. In: A list of items from Exercise 4.0.
# 2. Process: The program displays the list in four different orders without changing the original list.
# 3. Out: The list in four different orders, followed by the original list.
# 4. My four orders, and which ones modify the original: Alphabetical order: does not modify the original.
#    Reverse alphabetical order: does not modify the original.
#    Reversed order: does not modify the original.
#    Sorted order: creates a copy so the original is not changed.


# Your code below
items = ["apple", "banana", "orange", "grape"]

# Alphabetical order
print("Alphabetical:", sorted(items))

# Reverse alphabetical order
print("Reverse alphabetical:", sorted(items, reverse=True))

# Reversed order
print("Reversed:", list(reversed(items)))

# Sorted order using a copy
new_items = items.copy()
new_items.sort()
print("Sorted:", new_items)

# Check that the original list has not changed
print("Original list:", items)