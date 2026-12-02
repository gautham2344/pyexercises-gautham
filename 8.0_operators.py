"""Exercise 8.0 — Operators (bonus, not graded)

WHAT THE PROGRAM MUST DO
    Take two values of your choice and display, as a readable table, the result of every
    comparison between them and of the logical combinations of those results.

ANSWER THESE FIRST, in comments
    1. What goes in?
    2. What happens to it?
    3. What comes out?
    4. Which two values did you pick, and which comparison result surprised you?

WHAT THE AI CANNOT KNOW
    Your two values. Pick a pair where the answer is not obvious: two strings with
    different capitalisation, a number and the same number written as text, or zero and
    an empty string.

CHECK IT YOURSELF
    Predict each result before running. Count how many you got right.

DELIVERABLE
    This file, with your comments and your code.
"""
#    1. What goes in?
#       Two values I chose: the integer 0 and the empty string "".

#    2. What happens to it?
#       The program compares the two values with every comparison operator
#       (==, !=, <, >, <=, >=, is), combines those True/False results with
#       and / or / not, and also applies and / or / not to the values
#       themselves. A comparison Python refuses to make (int vs str with <)
#       is caught and shown as "TypeError" so the program does not crash.
#       Each result is checked against my prediction.

#    3. What comes out?
#       A table with one row per expression: the expression, the real
#       result, my prediction, and OK/WRONG, followed by my score.

#    4. Which two values did I pick, and which result surprised me?
#       0 and "". Both count as "empty" (bool() gives False for each), yet
#       0 == "" is False, because Python never treats a number and a string
#       as equal. The biggest surprise was that `a or b` gives "" and
#       `a and b` gives 0 instead of True/False: and/or return one of the
#       original values, not a boolean. Also, 0 < "" does not give False,
#       it crashes with a TypeError.
# Your code below

a = 0
b = ""


class _TypeErrorMarker:
    def __repr__(self):
        return "TypeError"


TYPE_ERROR = _TypeErrorMarker()


def evaluate(expression):
    """Evaluate the expression with a and b; return TYPE_ERROR if Python refuses."""
    try:
        return eval(expression, {}, {"a": a, "b": b})
    except TypeError:
        return TYPE_ERROR


# Expression -> my prediction, written before running the program
SECTIONS = {
    "Comparisons": {
        "a == b": False,
        "a != b": True,
        "a < b": TYPE_ERROR,
        "a > b": TYPE_ERROR,
        "a <= b": TYPE_ERROR,
        "a >= b": TYPE_ERROR,
        "a is b": False,
        "type(a) == type(b)": False,
    },
    "Logical combinations of the comparison results": {
        "(a == b) and (a != b)": False,
        "(a == b) or (a != b)": True,
        "not (a == b)": True,
        "(a < b) or (a == b)": TYPE_ERROR,
        "(a == b) or (a < b)": TYPE_ERROR,
        "(a < b) and (a > b)": TYPE_ERROR,
    },
    "Logical operators on the values themselves": {
        "bool(a)": False,
        "bool(b)": False,
        "not a": True,
        "not b": True,
        "a and b": 0,
        "a or b": "",
    },
}


def matches(prediction, result):
    """Strict match: True does not match 1, and "0" does not match 0."""
    if prediction is TYPE_ERROR or result is TYPE_ERROR:
        return prediction is result
    return type(prediction) is type(result) and prediction == result


def main():
    print(f"a = {a!r} ({type(a).__name__})")
    print(f"b = {b!r} ({type(b).__name__})")

    line = "-" * 64
    total = correct = 0

    for title, rows in SECTIONS.items():
        print()
        print(title.upper())
        print(line)
        print(f"{'Expression':<26} {'Result':<12} {'Predicted':<12} Check")
        print(line)
        for expr, prediction in rows.items():
            result = evaluate(expr)
            ok = matches(prediction, result)
            total += 1
            correct += ok
            print(f"{expr:<26} {result!r:<12} {prediction!r:<12} {'OK' if ok else 'WRONG'}")

    print()
    print(f"Score: {correct} / {total} predictions correct")


if __name__ == "__main__":
    main()
