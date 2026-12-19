# ---------------------------------------------------------------------------
# Commented by Antigravity
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# hanoi_solver: Solves the Tower of Hanoi puzzle for the given number of disks.
# Sets up three rods (all disks start on first_rod from largest to smallest)
# and records the state of all three rods after every single move.
# ---------------------------------------------------------------------------
def hanoi_solver(disks):
    first_rod = list(range(disks, 0, -1))
    middle_rod = []
    last_rod = []
    movements = [f'{first_rod} {middle_rod} {last_rod}']

    # -----------------------------------------------------------------------
    # moves: Recursive helper that moves `num_disks` from `first` to `last`
    # using `mid` as the helper rod:
    #   1. Move the top (num_disks - 1) disks out of the way to `mid`.
    #   2. Move the largest remaining disk directly to `last` and log it.
    #   3. Move those (num_disks - 1) disks from `mid` onto `last`.
    # -----------------------------------------------------------------------
    def moves(num_disks, first, mid, last):
        if num_disks == 0:
            return

        moves(num_disks - 1, first, last, mid)
        last.append(first.pop())
        movements.append(f'{first_rod} {middle_rod} {last_rod}')
        moves(num_disks - 1, mid, first, last)

    # -----------------------------------------------------------------------
    # Start the recursion to move all disks from first_rod to last_rod, then
    # return every recorded step separated by newlines.
    # -----------------------------------------------------------------------
    moves(disks, first_rod, middle_rod, last_rod)
    return '\n'.join(movements)