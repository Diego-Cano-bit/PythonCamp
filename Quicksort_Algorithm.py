# ---------------------------------------------------------------------------
# Commented by Antigravity
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# quick_sort: Sorts a list using the Quicksort divide-and-conquer algorithm.
# Base case: lists with 0 or 1 items are already sorted (returns a copy).
# ---------------------------------------------------------------------------
def quick_sort(arr):
    if len(arr) <= 1:
        return arr[:]

    # -----------------------------------------------------------------------
    # Partition step: Pick the first item as the pivot, then split every item
    # into three lists: smaller than, equal to, or greater than the pivot.
    # -----------------------------------------------------------------------
    pivot = arr[0]

    less_piv = []
    equal_piv = []
    great_piv = []
    for char in arr:
        if char < pivot:
            less_piv.append(char)
        elif char == pivot:
            equal_piv.append(char)
        else:
            great_piv.append(char)

    # -----------------------------------------------------------------------
    # Recursive step: Sort the smaller and larger lists, then combine all
    # three parts in order.
    # -----------------------------------------------------------------------
    sorted_less = quick_sort(less_piv)
    sorted_great = quick_sort(great_piv)

    return sorted_less + equal_piv + sorted_great