# ---------------------------------------------------------------------------
# Commented by Antigravity
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# range_of_numbers: Uses recursion to build a list of integers from start_num
# up to end_num (inclusive).
# Base case: when start_num equals end_num, return a single-item list.
# Recursive step: build the list up to end_num - 1, then append end_num.
# ---------------------------------------------------------------------------
def range_of_numbers(start_num,end_num):
    if start_num == end_num:
        return [start_num]

    numbers = range_of_numbers(start_num, end_num-1)
    numbers.append(end_num)
    return numbers