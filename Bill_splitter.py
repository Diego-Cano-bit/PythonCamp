# ---------------------------------------------------------------------------
# Commented by Antigravity
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# Initial setup: starting total, number of friends, and meal item costs
# ---------------------------------------------------------------------------
running_total = 0
num_of_friends = 4

appetizers = 37.89
main_courses = 57.34
desserts = 39.39
drinks = 64.11

# ---------------------------------------------------------------------------
# Calculate the subtotal before tip
# ---------------------------------------------------------------------------
running_total += appetizers + main_courses + desserts + drinks
print(f'Total bill so far: {running_total:.2f}')

# ---------------------------------------------------------------------------
# Calculate a 25% tip and add it to the running total
# ---------------------------------------------------------------------------
tip = running_total * 0.25
print(f'Tip amount: {tip:.2f}')

running_total += tip
print(f'Total with tip: {running_total:.2f}')

# ---------------------------------------------------------------------------
# Split the final bill evenly among all friends and round to 2 decimal places
# ---------------------------------------------------------------------------
final_bill = running_total / num_of_friends
print(f'Bill per person: {final_bill:.2f}')

each_pays = round(final_bill, 2)
print(f'Each person pays: {each_pays:.2f}')