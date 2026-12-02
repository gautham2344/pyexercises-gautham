"""Exercise 8.1 — Bitwise operators (bonus, not graded)

WHAT THE PROGRAM MUST DO
    Represent a set of permissions as bits, combine two of them, test whether a third is
    present, then add it and remove one.

ANSWER THESE FIRST, in comments
    1. What goes in?
    2. What happens to it?
    3. What comes out?
    4. What are your permissions about? Not files: invent a set from your own field,
       such as who may view, edit and publish a campaign.

WHAT THE AI CANNOT KNOW
    Your permission set and what each one means in your context.

CHECK IT YOURSELF
    Display the value in binary at each step and read the bits yourself.

DELIVERABLE
    This file, with your comments and your code.
"""
# 1. What goes in?
#    Five permissions for a marketing campaign, each stored as one bit
#    of an integer, plus the role I build for one team member.
#
# 2. What happens to it?
#    - Two permissions are combined with OR (|) to create a role.
#    - A third permission is tested with AND (&) to see if it is present.
#    - It is then added with OR (|).
#    - One permission is removed with AND NOT (& ~).
#    After every step the value is shown in binary so each bit can be read.
#
# 3. What comes out?
#    For each step: the permission value as a decimal number, in binary,
#    and the list of permissions it contains, plus the answer to the
#    "is PUBLISH present?" test before and after adding it.
#
# 4. What are my permissions about?
#    Who may do what on a marketing campaign:
#      VIEW            (bit 0)  see the campaign brief and creatives
#      EDIT            (bit 1)  change copy, visuals and targeting
#      APPROVE_BUDGET  (bit 2)  sign off on the media spend
#      PUBLISH         (bit 3)  push the campaign live on the channels
#      VIEW_ANALYTICS  (bit 4)  see performance data (reach, CTR, ROI)
#    Scenario: a junior content creator starts with VIEW and EDIT. Before
#    launch they are trusted to publish, so PUBLISH is added. Once the
#    campaign is live the creative is frozen, so EDIT is removed.
# Your code below

# Each permission is a power of two, so each one occupies a single bit
VIEW           = 0b00001   # 1
EDIT           = 0b00010   # 2
APPROVE_BUDGET = 0b00100   # 4
PUBLISH        = 0b01000   # 8
VIEW_ANALYTICS = 0b10000   # 16

PERMISSIONS = {
    "VIEW": VIEW,
    "EDIT": EDIT,
    "APPROVE_BUDGET": APPROVE_BUDGET,
    "PUBLISH": PUBLISH,
    "VIEW_ANALYTICS": VIEW_ANALYTICS,
}

BITS = 5  # number of bits to display


def names(value):
    """List the names of the permissions whose bit is set in value."""
    found = [name for name, bit in PERMISSIONS.items() if value & bit]
    return ", ".join(found) if found else "(none)"


def show(step, value):
    print(f"{step:<36} {value:>3}   {value:0{BITS}b}   {names(value)}")


def has(value, permission):
    return value & permission != 0


# Reference table: which bit is which permission
print("PERMISSION BITS")
print("-" * 40)
for name, bit in PERMISSIONS.items():
    print(f"{name:<16} {bit:>3}   {bit:0{BITS}b}")

print()
print("BITS READ RIGHT TO LEFT: VIEW, EDIT, APPROVE_BUDGET, PUBLISH, VIEW_ANALYTICS")
print("-" * 90)
print(f"{'Step':<36} {'Dec':>3}   {'Bin':<{BITS}}   Permissions")
print("-" * 90)

# Step 1: combine two permissions with OR
creator = VIEW | EDIT
show("1. Combine VIEW | EDIT", creator)

# Step 2: test whether a third permission is present with AND
print(f"2. Test PUBLISH: {creator:0{BITS}b} & {PUBLISH:0{BITS}b} = "
      f"{creator & PUBLISH:0{BITS}b}  ->  has PUBLISH? {has(creator, PUBLISH)}")

# Step 3: add the third permission with OR
creator = creator | PUBLISH
show("3. Add PUBLISH (| PUBLISH)", creator)
print(f"   Test again -> has PUBLISH? {has(creator, PUBLISH)}")

# Step 4: remove one permission with AND NOT
creator = creator & ~EDIT
show("4. Remove EDIT (& ~EDIT)", creator)
print(f"   Test -> has EDIT? {has(creator, EDIT)}")