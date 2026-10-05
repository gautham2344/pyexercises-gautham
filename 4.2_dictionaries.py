"""Exercise 4.2 — Working with a dictionary

WHAT THE PROGRAM MUST DO
    Describe one real object from your field using a dictionary of at least five fields,
    then read it, change it, remove one field, and display every field with its value.

ANSWER THESE FIRST, in comments at the top of your file
    1. What goes in?
    2. What happens to it?
    3. What comes out?
    4. What object did you describe, which five fields did you choose, and why those?
       A field you would never actually use does not count.

WHAT THE AI CANNOT KNOW
    Your object and your fields. A campaign, a customer, a product, a store, a supplier.
    Choose something you would genuinely have to describe in your job.

CHECK IT YOURSELF
    Ask your program for a field that does not exist. Note what happens in a comment,
    then make it survive that case.

DELIVERABLE
    This file, with your comments and your code.
"""

# 1. In: Information about a person.
# 2. Process:The program reads information, changes the age, removes the city,
#    and checks if a field exists.
# 3. Out:The person's information after the changes.
# 4. My object, my five fields, and why those:My object is a person.
#    Name: to identify the person.
#    Age: to know the person's age.
#    City: to know where the person lives.
#    Role: to know their job.
#    Department: to know which department they work in.


# Your code below
person = {
    "name": "Emma",
    "age": 30,
    "city": "New York",
    "role": "Doctor",
    "email": "alice@email.com"
}

# Reading information
print("Name:", person["name"])
print("Age:", person["age"])
print("City:", person["city"])

# Changing information
person["age"] = 31

# Removing information
person.pop("city")

# Checking for a field that does not exist
print("Phone:", person.get("phone", "Phone does not exist"))

# Displaying every field and value
for key in person:
    print(key, ":", person[key])
