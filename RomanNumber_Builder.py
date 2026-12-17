# ---------------------------------------------------------------------------
# Commented by Antigravity
# ---------------------------------------------------------------------------

#Dayli Coding Challenge

# ---------------------------------------------------------------------------
# Function: to_roman
# Converts a positive integer into its Roman numeral string representation
# by greedily subtracting the largest possible numeral values in order.
# ---------------------------------------------------------------------------
def to_roman(num):
    # -----------------------------------------------------------------------
    # Lookup table mapping integer values to Roman numerals (largest to smallest)
    # -----------------------------------------------------------------------
    roman_nums = {
        1000 : 'M',
        900 : 'CM',
        500 : 'D',
        400 : 'CD',
        100 : 'C',
        90 : 'XC',
        50 : 'L',
        40 : 'XL',
        10 : 'X',
        9 : 'IX',
        5 : 'V',
        4 : 'IV',
        1 : 'I'
        }

    # -----------------------------------------------------------------------
    # Build the Roman numeral string by subtracting each value while it fits
    # -----------------------------------------------------------------------
    result = ""
    for value,symbol in roman_nums.items():
        while num >= value:
            num -= value
            result += symbol

    return result

# ---------------------------------------------------------------------------
# Example usage: test the converter with sample years
# ---------------------------------------------------------------------------
print(to_roman(1994))  # Output: MCMXCIV
print(to_roman(2023))  # Output: MMXXIII