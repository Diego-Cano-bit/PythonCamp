#Dayli Coding Challenge

def to_roman(num):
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

    result = ""
    for value,symbol in roman_nums.items():
        while num >= value:
            num -= value
            result += symbol

    return result

print(to_roman(1994))  # Output: MCMXCIV
print(to_roman(2023))  # Output: MMXXIII