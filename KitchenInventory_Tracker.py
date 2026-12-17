# ---------------------------------------------------------------------------
# Commented by Antigravity
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# Initial kitchen inventory counts
# ---------------------------------------------------------------------------
available_eggs = 1
available_flour = 2
available_sugar = 3

# ---------------------------------------------------------------------------
# Display the total number of items and the count of each ingredient
# ---------------------------------------------------------------------------
def check_kitchen_stock():
    total_items = available_eggs + available_flour + available_sugar
    print(f'The kitchen has {total_items} total items:')
    print(f'- {available_eggs} eggs')
    print(f'- {available_flour} flour')
    print(f'- {available_sugar} sugar')

check_kitchen_stock()

# ---------------------------------------------------------------------------
# Deduct a requested number of eggs if enough are available
# ---------------------------------------------------------------------------
def use_eggs(available_eggs, eggs_to_use):
    if eggs_to_use > available_eggs:
        print('The kitchen does not have enough eggs.')
        return available_eggs

    print(f'{eggs_to_use} egg(s) used out of {available_eggs} available.')
    return available_eggs - eggs_to_use

# ---------------------------------------------------------------------------
# Call use_eggs without saving the returned value (global count stays unchanged)
# ---------------------------------------------------------------------------
use_eggs(available_eggs, 1)
print(available_eggs)

# ---------------------------------------------------------------------------
# Attempt to make a fried egg if at least 1 egg is available, then return
# the updated egg count
# ---------------------------------------------------------------------------
def make_fried_egg(available_eggs):
    has_enough_eggs = available_eggs >= 1

    if has_enough_eggs:
        available_eggs = use_eggs(available_eggs, 1)
        print('Made a fried egg. Yummy!')
    else:
        print('Could not make a fried egg. Not enough eggs!')

    return available_eggs

# ---------------------------------------------------------------------------
# Cook a fried egg, update the inventory, and check the remaining stock
# ---------------------------------------------------------------------------
available_eggs = make_fried_egg(available_eggs)

check_kitchen_stock()