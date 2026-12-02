"""Exercise 10.0 — Checking the shape of text (bonus, not graded)

WHAT THE PROGRAM MUST DO
    Validate three pieces of information typed by the user, and only save them when all
    three are acceptable.

ANSWER THESE FIRST, in comments
    1. What goes in?
    2. What happens to it?
    3. What comes out?
    4. What are your three fields, and what makes a value acceptable for each? Write the
       rule in plain English before writing any pattern.

WHAT THE AI CANNOT KNOW
    Your three rules. "A valid email" is not a rule, it is a wish. Say what you accept
    and what you reject, and be ready to defend a borderline case.

WHAT TO WATCH
    An assistant will hand you a pattern that looks like line noise. Do not accept it
    until it has explained it to you piece by piece, and you have written that
    explanation in your own words above it.

CHECK IT YOURSELF
    For each field, prepare one value that must pass and two that must fail. Run all
    nine. Any surprise goes in a comment.

DELIVERABLE
    This file, with your comments and your code.
"""

# 1. What goes in?
#    Three pieces of text typed by the user: a full name, an email
#    address and a French mobile phone number.
#
# 2. What happens to it?
#    Each value has its outer spaces removed. Then it is checked against
#    a pattern (a regular expression) that describes the shape it must
#    have. Every field is checked, even when an earlier one fails, so
#    the user sees all their mistakes at once.
#
# 3. What comes out?
#    If all three fields are valid, the values are saved as one line in
#    "registrations.csv" and a confirmation message is shown.
#    If any field is invalid, nothing is saved. The program says which
#    field(s) failed and why.
#
# 4. What are the three fields, and what makes a value acceptable?
#
#    FIELD 1: FULL NAME
#      ACCEPT: one or more words made of letters. Accented letters are
#              allowed (é, è, ç, ï...). Words can be joined by ONE space,
#              ONE hyphen or ONE apostrophe ("Marie-Claire D'Arcy").
#              The name must start and end with a letter. 2 to 50
#              characters in total.
#      REJECT: digits, symbols, a name that starts or ends with a
#              space/hyphen/apostrophe, double separators ("Anne  Marie"),
#              a single letter.
#      DEFENCE OF A BORDERLINE CASE: "Anne  Marie" (two spaces) is
#              rejected. It is almost certainly a typo, and saving it
#              would make duplicate names harder to spot.
#
#    FIELD 2: EMAIL
#      ACCEPT: a local part (letters, digits, and . _ % + -), then
#              exactly one "@", then a domain made of one or more labels
#              separated by dots, ending in a final part of at least 2
#              letters (.fr, .com, .paris).
#      REJECT: no "@", more than one "@", spaces, no dot in the domain
#              ("marie@gmail"), a final part that is only 1 letter or has
#              digits.
#      This is a SHAPE check, not proof that the address exists. Only
#      sending a confirmation email can prove that.
#
#    FIELD 3: FRENCH MOBILE NUMBER
#      ACCEPT: starts with 06 or 07 (or +33 6 / +33 7), followed by
#              8 more digits. The digits can be grouped in pairs separated
#              by a space or a dot, or written with no separator.
#              e.g. "06 12 34 56 78", "0712345678", "+33 6 12 34 56 78"
#      REJECT: landlines (01–05, 09), too few or too many digits,
#              letters, dashes.
#      DEFENCE: landlines are rejected on purpose because the program
#              is supposed to be able to send an SMS.

#Your code below


import re
import csv

# ---------------------------------------------------------------------
# PATTERN 1: NAME
#   [A-Za-zÀ-ÖØ-öø-ÿ]+
#       -> one or more letters. The ranges À-Ö, Ø-ö, ø-ÿ cover accented
#          Latin letters. The symbols × and ÷ sit between those ranges
#          and are skipped on purpose.
#   (?: ... )*
#       -> a group that does not "capture" anything. It can repeat zero
#          or more times, so this is how extra words get added.
#   [ '\-]
#       -> exactly ONE separator: a space, an apostrophe or a hyphen.
#          (The hyphen is escaped so it is not read as a range.)
#   [A-Za-zÀ-ÖØ-öø-ÿ]+   (inside the group)
#       -> after every separator there must be letters again. That is
#          why the name cannot end with "-" or have two separators in a
#          row.
#   re.fullmatch makes the WHOLE string match, from first character to
#   last, so nothing extra can be hidden before or after.
#   The 2–50 length rule is checked separately with len(). That is
#   clearer than putting it in the pattern.
# ---------------------------------------------------------------------
NAME_PATTERN = r"[A-Za-zÀ-ÖØ-öø-ÿ]+(?:[ '\-][A-Za-zÀ-ÖØ-öø-ÿ]+)*"

# ---------------------------------------------------------------------
# PATTERN 2: EMAIL
#   [A-Za-z0-9._%+\-]+
#       -> the local part: one or more letters, digits or . _ % + -
#          No spaces, and no "@" (because "@" is not in the list).
#   @
#       -> exactly one at-sign.
#   [A-Za-z0-9\-]+
#       -> the first domain label, e.g. "gmail" or "sciencespo".
#   (?:\.[A-Za-z0-9\-]+)*
#       -> zero or more extra labels, each starting with a dot,
#          e.g. ".mail" in "student.mail.fr".
#   \.[A-Za-z]{2,}
#       -> a literal dot (escaped, because a bare "." means "any
#          character"), then at least 2 LETTERS for the final part.
# ---------------------------------------------------------------------
EMAIL_PATTERN = r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9\-]+(?:\.[A-Za-z0-9\-]+)*\.[A-Za-z]{2,}"

# ---------------------------------------------------------------------
# PATTERN 3: FRENCH MOBILE
#   (?:0|\+33 ?)
#       -> starts with "0" OR "+33". The "+" is escaped because "+"
#          normally means "one or more". " ?" means an optional space.
#   [67]
#       -> the next digit must be 6 or 7 (mobiles only).
#   (?:[ .]?\d{2}){4}
#       -> exactly 4 times: an optional space or dot, then 2 digits.
#          That gives the 8 remaining digits, grouped in pairs.
# ---------------------------------------------------------------------
PHONE_PATTERN = r"(?:0|\+33 ?)[67](?:[ .]?\d{2}){4}"


def validate_name(value):
    """Return an error message, or None if the name is valid."""
    if not (2 <= len(value) <= 50):
        return "Name must be between 2 and 50 characters."
    if not re.fullmatch(NAME_PATTERN, value):
        return ("Name may only contain letters, with single spaces, "
                "hyphens or apostrophes between words.")
    return None


def validate_email(value):
    if not re.fullmatch(EMAIL_PATTERN, value):
        return "Email must look like name@domain.ext (no spaces, one @)."
    return None


def validate_phone(value):
    if not re.fullmatch(PHONE_PATTERN, value):
        return "Phone must be a French mobile: 06/07 + 8 digits (e.g. 06 12 34 56 78)."
    return None


def save(name, email, phone, filename="registrations.csv"):
    """Add one line to the CSV file. Only called when all 3 fields are valid."""
    with open(filename, "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([name, email, phone])


def run_tests():
    """CHECK IT YOURSELF: one value that must pass + two that must fail, per field."""
    cases = [
        (validate_name,  "Marie-Claire D'Arcy",    True),   # must pass
        (validate_name,  "J0hn Smith",             False),  # digit inside
        (validate_name,  "-Anna",                  False),  # starts with hyphen
        (validate_email, "marie.dubois@gmail.com", True),   # must pass
        (validate_email, "marie.dubois@gmail",     False),  # no .ext
        (validate_email, "marie dubois@gmail.com", False),  # space
        (validate_phone, "06 12 34 56 78",         True),   # must pass
        (validate_phone, "05 12 34 56 78",         False),  # landline
        (validate_phone, "06 12 34 56",            False),  # too short
    ]
    print("Running the 9 checks...")
    for func, value, should_pass in cases:
        passed = func(value) is None
        status = "OK  " if passed == should_pass else "FAIL"
        print(f"  {status} {func.__name__:<15} {value!r:<26} -> {'valid' if passed else 'invalid'}")
    print()

# ---------------------------------------------------------------------
# RESULTS / SURPRISES
#   All 9 planned checks behaved as expected.
#   While trying borderline values, I found these SURPRISES. They are
#   all ACCEPTED even though they could look wrong:
#   - "a..b@x.com"      : two dots in a row in the email. The local part
#                         allows any mix of dots, so the pattern lets it
#                         through. Real email providers reject this.
#   - "a@-x-.com"       : a domain label that starts/ends with a hyphen.
#                         This is not a valid real domain, but the
#                         pattern does not forbid it.
#   - "06.12 34.56 78"  : mixed separators (dots AND spaces). Each pair
#                         is checked on its own, so mixing them is not
#                         caught. I decided to keep this: the digits are
#                         still correct.
#   - "+33 6 12 34 56 78": accepted, as intended (international format).
#   I left the two email cases as they are, because the goal is to catch
#   typos, not to copy the full email standard (RFC 5322).
# ---------------------------------------------------------------------


def main():
    run_tests()

    name  = input("Full name: ").strip()
    email = input("Email: ").strip()
    phone = input("French mobile number: ").strip()

    errors = {
        "Name":  validate_name(name),
        "Email": validate_email(email),
        "Phone": validate_phone(phone),
    }
    problems = {field: msg for field, msg in errors.items() if msg}

    if problems:
        print("\nNothing was saved. Please fix:")
        for field, msg in problems.items():
            print(f"  - {field}: {msg}")
    else:
        save(name, email, phone)
        print("\nAll three fields are valid. Saved to registrations.csv.")


if __name__ == "__main__":
    main()