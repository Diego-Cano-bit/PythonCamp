# ---------------------------------------------------------------------------
# Commented by Antigravity
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# countup: Uses recursion to build a list counting up from 1 to `number`.
# Base case: if `number` is less than 1, return an empty list.
# Recursive step: get the list for `number - 1`, then append `number`.
# ---------------------------------------------------------------------------
def countup(number):
    if number < 1:
        return []
    count_list = countup(number - 1)
    count_list.append(number)
    return count_list

# ---------------------------------------------------------------------------
# Sample test call: Prints [1, 2, 3, 4, 5].
# ---------------------------------------------------------------------------
print(countup(5))