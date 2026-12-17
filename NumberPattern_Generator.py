# ---------------------------------------------------------------------------
# Commented by Antigravity
# ---------------------------------------------------------------------------

'''In this lab you will practice the basics of Python by building a small app that creates a number pattern.

Objective: Fulfill the user stories below and get all the tests to pass to complete the lab.

User Stories:

You should define a function named number_pattern that takes a single parameter n (representing a positive integer).
number_pattern should use a for loop.
number_pattern(n) should return a string containing all integers from 1 through n, inclusive, separated by spaces. For example, number_pattern(4) should return the string 1 2 3 4.
If the argument passed to the function is not an integer value, the function should return Argument must be an integer value.
If the argument passed to the function is less than 1, the function should return Argument must be an integer greater than 0.
Tests:
Task:1. You should have a number_pattern function.
Task:2. The number_pattern function should have one parameter named n.
Task:3. Your number_pattern function should use a for loop.
Task:4. number_pattern(4) should return 1 2 3 4.
Task:5. number_pattern(12) should return 1 2 3 4 5 6 7 8 9 10 11 12.
Task:6. number_pattern should return a space-separated list of numbers for any positive integer.
Task:7. number_pattern should return Argument must be an integer value. when passed a value that is not an integer.
Task:8. number_pattern should return Argument must be an integer greater than 0. when passed a non-positive integer.'''

# ---------------------------------------------------------------------------
# number_pattern Function
# Validates that n is a positive integer, then builds and returns a
# space-separated string of numbers from 1 up to n.
# ---------------------------------------------------------------------------
def number_pattern(n):
    # -----------------------------------------------------------------------
    # Input Validation
    # Reject non-integers (including booleans) and numbers less than 1.
    # -----------------------------------------------------------------------
    if not isinstance(n, int) or isinstance(n, bool):
        return('Argument must be an integer value.')
    elif n < 1:
        return('Argument must be an integer greater than 0.')
 #   num_list = []
  #  for number in range(1, n + 1):
   #     num_list.append(str(number))
    #return ' '.join(num_list)
    # -----------------------------------------------------------------------
    # Build & Return Pattern
    # Convert each number from 1 to n into a string and join with spaces.
    # -----------------------------------------------------------------------
    return ' '.join([str(num) for num in range(1, n + 1)])

# ---------------------------------------------------------------------------
# Example Output
# Test the function with sample positive integers.
# ---------------------------------------------------------------------------
print(number_pattern(4))
print(number_pattern(12))