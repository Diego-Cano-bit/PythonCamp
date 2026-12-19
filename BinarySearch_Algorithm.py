# ---------------------------------------------------------------------------
# Commented by Antigravity
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# binary_search: Searches for a value inside a sorted list by repeatedly
# cutting the search range in half.
# It also records each middle value checked in path_to_target and returns
# that path along with a message telling whether (and where) the value was found.
# ---------------------------------------------------------------------------
def binary_search(search_list, value):
    path_to_target = []
    low = 0
    high = len(search_list) - 1
    
    # -----------------------------------------------------------------------
    # Search loop: Keep checking the middle of the current range until the
    # value is found or the search range becomes empty (low > high).
    # If the target is larger, discard the left half; if smaller, discard the
    # right half.
    # -----------------------------------------------------------------------
    while low <= high:
        mid = (low + high) // 2
        value_at_middle = search_list[mid]
        path_to_target.append(value_at_middle)
        
        if value == value_at_middle:
            return path_to_target, f'Value found at index {mid}'
        elif value > value_at_middle:
            low = mid + 1
        else:
            high = mid - 1
    
    return [], "Value not found"

# ---------------------------------------------------------------------------
# Sample test calls: Runs binary_search on a few sorted lists to show both
# found values and a missing value.
# ---------------------------------------------------------------------------
print(binary_search([1, 2, 3, 4, 5], 3))
print(binary_search([1, 2, 3, 4, 5, 9], 4))
print(binary_search([1, 3, 5, 9, 14, 22], 10))