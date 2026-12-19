# ---------------------------------------------------------------------------
# Commented by Antigravity
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# verify_card_number: Checks if a credit card number is valid using the Luhn
# algorithm. Strips hyphens and spaces, reverses the digits, and sums the
# odd-positioned and doubled even-positioned digits.
# ---------------------------------------------------------------------------
def verify_card_number(card):
    card_clean = card.replace('-','').replace(' ','')
    reversed_card = card_clean[::-1]

    # -----------------------------------------------------------------------
    # Odd positions (from the right): Add every other digit starting at index 0.
    # -----------------------------------------------------------------------
    sum_odd_dig = 0
    for digit in reversed_card[::2]:
        sum_odd_dig += int(digit)
    
    # -----------------------------------------------------------------------
    # Even positions (from the right): Double each digit starting at index 1.
    # If the result is 10 or more, add its two digits together (e.g., 14 -> 1+4).
    # -----------------------------------------------------------------------
    sum_even_dig = 0
    for digit in reversed_card[1::2]:
        num = int(digit) * 2
        if num >= 10:
            num = (num // 10) + (num % 10)
        sum_even_dig += num

    # -----------------------------------------------------------------------
    # Final check: A card number is valid if the combined total is divisible by 10.
    # -----------------------------------------------------------------------
    total = sum_odd_dig + sum_even_dig
    if total % 10 == 0:
        return 'VALID!'
    else:
        return 'INVALID!'