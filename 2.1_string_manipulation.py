"""Exercise 2.1 — Transforming text (homework)

WHAT THE PROGRAM MUST DO
    Ask the user for a sentence, then display four different transformations of it.

ANSWER THESE FIRST, in comments at the top of your file
    1. What goes in?
    2. What happens to it?
    3. What comes out?
    4. Which four transformations did you choose, and in what situation would each of
       them be useful? One line each.

WHAT THE AI CANNOT KNOW
    Your four transformations. Pick them yourself. Open ../examples/strings/string_methods.py
    to see what is available, then choose, then justify.

    A transformation that produces the same thing as another one does not count as two.

CHECK IT YOURSELF
    Run it with a sentence that has spaces at both ends and a capital in the middle.
    For each of your four results, say in a comment whether it is what you expected.

DELIVERABLE
    This file, with your comments and your code.
"""

# 1. In:  A sentence entered by the user.
# 2. Process: The program applies four different transformations to the sentence.
# 3. Out: The program displays four transformed versions of the sentence.
# 4. My four transformations, and when each is useful:
# upper() - Changes all letters to uppercase, useful for making text stand out.
# lower() - Changes all letters to lowercase, useful for standardizing text.
# strip() - Removes spaces from the beginning and end, useful for cleaning text.
# replace() - Replaces spaces with another character, useful for changing the format of text.


# Your code below


sentence = input("Enter a sentence: ")
#Changes all letters to capital letters.
print(sentence.upper())

# Changes all letters to lowercase letters
print(sentence.lower())

# Removes spaces from the beginning and end.
print(sentence.strip())

# Changes spaces into another character.

print(sentence.replace(" ", "-"))