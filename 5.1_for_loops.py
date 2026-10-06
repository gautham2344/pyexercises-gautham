"""Exercise 5.1 — Doing the same thing to every item

WHAT THE PROGRAM MUST DO
    Take the list you built in exercise 4.0 and, for every item, display a line that
    combines the item, its position, and something computed about it.

ANSWER THESE FIRST, in comments at the top of your file
    1. What goes in?
    2. What happens to it?
    3. What comes out?
    4. What did you compute for each item, and what does the reader learn from that line?

WHAT THE AI CANNOT KNOW
    Your list from 4.0, and what is worth computing about its items. Length of the name,
    share of a total, position in a ranking, whether the item passes a threshold you set.
    Open your 4.0 file, copy the list across, and say in a comment what you decided.

CHECK IT YOURSELF
    Count the lines your program printed. There must be exactly as many as items in your
    list. If there is one more or one less, you have an off-by-one, and it is worth
    understanding now rather than in the exam.

DELIVERABLE
    This file, with your comments and your code.
"""

# 1. In: A list of names goes in.
# 2. Process: The program uses a for loop to go through each name in the list.
# 3. Out: The program prints each name, its position, and the length of the name.
# 4. What I compute for each item, and why it is worth showing:  I computed the length of each name. The reader learns the position of each name in the list and how many letters are in the name.



# Your code below

#   using for loop
list_names = ["Harry", "Tony", "Henry", "Johnathan"]

print("Names and their information")

position = 0

for name in list_names:
    print(name, "is at position", position, "and has", len(name), "letters")
    position = position + 1