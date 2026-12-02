"""Exercise 9.0 — Surviving what you did not expect

Useful for the final exam: two campaigns in the exam dataset have zero conversions.

WHAT THE PROGRAM MUST DO
    Ask the user for a number, divide something by it, and keep running whatever the
    user types. Never crash.

ANSWER THESE FIRST, in comments at the top of your file
    1. What goes in?
    2. What happens to it?
    3. What comes out?
    4. Which two different failures can happen here, and should they produce the same
       message to the user? Decide before coding.

WHAT THE AI CANNOT KNOW
    Your answer to question 4, and how many attempts you allow before giving up.

    An assistant will often propose catching every error at once. Find out why catching
    each failure separately is better, and write the reason in a comment.

CHECK IT YOURSELF
    Run it with: a normal number, then zero, then the word "abc", then an empty line.
    Four runs, four behaviours, all described in a comment. If any of them stopped your
    program, it is not finished.

DELIVERABLE
    This file, with your comments and your code.
"""

# 1. In: one line of text typed by the user. It should be the number of
#    conversions for a campaign, but it can be anything, including nothing.
#
# 2. Process: clean the text, turn it into a number, then divide a fixed
#    campaign spend by it to get the cost per conversion. If any step fails,
#    explain why and ask again, up to MAX_ATTEMPTS times.
#
# 3. Out: the cost per conversion, or a clear message saying why there is no
#    result. The program never crashes.
#
# 4. The two failures, and whether they deserve the same message:
#    a) The input is not a number ("abc", or an empty line) -> ValueError.
#       This is the user's mistake, so the user can fix it: say what was wrong
#       and ask again.
#    b) The input is a valid number, but it is 0 -> ZeroDivisionError.
#       This is not a mistake. The data really is zero (two campaigns in the
#       exam dataset have 0 conversions), and the answer is "cost per
#       conversion is undefined". Asking again would be pointless, so we
#       report it and stop.
#    So no, they should NOT get the same message. One means "fix your input",
#    the other means "your input is fine, but the result doesn't exist".
#    (An empty line also gets its own message, because "you typed nothing" is
#    clearer than "'' is not a number".)
#
# Attempts allowed: 3. After that we stop politely instead of looping forever.
#
# WHY CATCH EACH FAILURE SEPARATELY instead of catching all errors at once
# (a bare `except:` or `except Exception:`):
#    - Each failure needs a different message and a different action (retry
#      or stop). One catch-all can only say "something went wrong".
#    - A catch-all also hides bugs in MY code. A typo like `TOTAL_SPNED` would
#      raise a NameError, get swallowed, and show up as "invalid input"
#      forever, when the problem has nothing to do with the user.
#    - A bare `except:` even catches Ctrl+C, so the user can't quit.
#    Catching only the errors I expect, and saying how I handle each one,
#    means anything unexpected still shows up loudly where I can fix it.
#
# CHECK IT YOURSELF: four runs, four behaviours
#    "25"  -> prints "Cost per conversion: 60.00" and ends.
#    "0"   -> prints that cost per conversion is undefined (zero conversions)
#             and ends. It doesn't ask again, because 0 is valid data.
#    "abc" -> prints "'abc' is not a number..." and asks again (attempt 2/3).
#    ""    -> prints "You didn't type anything..." and asks again.
#    Three bad inputs in a row -> "No valid number after 3 attempts" and ends.
#    Ctrl+D / Ctrl+C -> prints "Input closed" and ends.
#    None of these stops the program with an error.


TOTAL_SPEND = 1500.0   # campaign spend we divide by the number of conversions
MAX_ATTEMPTS = 3


def ask_and_divide():
    for attempt in range(1, MAX_ATTEMPTS + 1):
        # Reading input can fail too, if the user presses Ctrl+D or Ctrl+C
        try:
            raw = input(f"Number of conversions (attempt {attempt}/{MAX_ATTEMPTS}): ")
        except (EOFError, KeyboardInterrupt):
            print("\nInput closed. Stopping without a result.")
            return None

        text = raw.strip()

        # Empty line: handled before conversion so it gets its own message
        if text == "":
            print("You didn't type anything. Please enter a number.")
            continue

        # Failure (a): not a number -> the user can fix it, so try again
        try:
            conversions = float(text)
        except ValueError:
            print(f"'{text}' is not a number. Use digits, e.g. 25 or 12.5.")
            continue

        # Failure (b): zero -> valid data, but there is no result, so stop
        try:
            result = TOTAL_SPEND / conversions
        except ZeroDivisionError:
            print("Zero conversions: cost per conversion is undefined for this campaign.")
            return None

        print(f"Cost per conversion: {result:.2f}")
        return result

    print(f"No valid number after {MAX_ATTEMPTS} attempts. Giving up.")
    return None


if __name__ == "__main__":
    ask_and_divide()