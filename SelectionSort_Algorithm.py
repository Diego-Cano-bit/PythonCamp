# ---------------------------------------------------------------------------
# Commented by Antigravity
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# selection_sort: Sorts a list in place by repeatedly finding the smallest
# remaining value and swapping it into the next position at the front.
# ---------------------------------------------------------------------------
def selection_sort(arr):

    # -----------------------------------------------------------------------
    # Outer loop: Move the boundary between the sorted and unsorted parts of
    # the list forward one position at a time.
    # -----------------------------------------------------------------------
    for i in range(len(arr) - 1):
        min_index = i
        # -------------------------------------------------------------------
        # Inner loop: Search the unsorted portion for the index of the
        # smallest element.
        # -------------------------------------------------------------------
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_index]:
                min_index = j
        # Swap the smallest element found into position i if it isn't already there.
        if min_index != i:
            arr[i], arr[min_index] = arr[min_index], arr[i]
            
    return arr