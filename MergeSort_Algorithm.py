# ---------------------------------------------------------------------------
# Commented by Antigravity
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# merge_sort: Sorts a list in place using divide-and-conquer.
# It splits the list into two halves, recursively sorts each half, and then
# merges the sorted halves back together in order.
# ---------------------------------------------------------------------------
def merge_sort(array):
    if len(array) <= 1:
        return
    
    # -----------------------------------------------------------------------
    # Divide step: Split the list in half and recursively sort both parts.
    # -----------------------------------------------------------------------
    middle_point = len(array) // 2
    left_part = array[:middle_point]
    right_part = array[middle_point:]
    
    merge_sort(left_part)
    merge_sort(right_part)
    
    # -----------------------------------------------------------------------
    # Merge step: Compare elements from left_part and right_part one by one
    # and write the smaller value back into `array`.
    # -----------------------------------------------------------------------
    left_array_index = 0
    right_array_index = 0
    sorted_index = 0
    
    while left_array_index < len(left_part) and right_array_index < len(right_part):
        if left_part[left_array_index] < right_part[right_array_index]:
            array[sorted_index] = left_part[left_array_index]
            left_array_index += 1
        else:
            array[sorted_index] = right_part[right_array_index]
            right_array_index += 1
        sorted_index += 1
    
    # -----------------------------------------------------------------------
    # Leftover elements: Copy any remaining items from left_part or right_part
    # (only one of these two loops will actually run).
    # -----------------------------------------------------------------------
    while left_array_index < len(left_part):
        array[sorted_index] = left_part[left_array_index]
        left_array_index += 1
        sorted_index += 1
    
    while right_array_index < len(right_part):
        array[sorted_index] = right_part[right_array_index]
        right_array_index += 1
        sorted_index += 1

# ---------------------------------------------------------------------------
# Main execution: Prints a sample list before and after sorting it with merge_sort.
# ---------------------------------------------------------------------------
if __name__ == '__main__':
    numbers = [4, 10, 6, 14, 2, 1, 8, 5]
    print('Unsorted array: ')
    print(numbers)
    merge_sort(numbers)
    print('Sorted array: ')
    print(numbers)