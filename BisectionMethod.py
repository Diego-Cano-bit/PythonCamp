# ---------------------------------------------------------------------------
# Commented by Antigravity
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# square_root_bisection: Approximates the square root of a number using the
# bisection method (repeatedly narrowing down an interval where the answer lies).
# ---------------------------------------------------------------------------
def square_root_bisection(number ,tolerance = 0.01,max_num = 100):

    # -----------------------------------------------------------------------
    # Edge cases: Negative numbers have no real square root, so raise an error.
    # For 0 and 1, the square root is the number itself.
    # -----------------------------------------------------------------------
    if number < 0:
        raise ValueError('Square root of negative number is not defined in real numbers')
    elif number == 0 or number == 1:
        print(f'The square root of {number} is {number}')
        return number
    else:
        low = 0
        high = max(1, number)
        # -------------------------------------------------------------------
        # Bisection loop: Test the midpoint up to max_num times. Stop once
        # the range is small enough (within tolerance). Otherwise, move low
        # or high to keep the true square root inside the interval.
        # -------------------------------------------------------------------
        for i in range(max_num):
            mid = (low + high) / 2
            if abs(high - low) <= tolerance:
                print(f'The square root of {number} is approximately {mid}')
                return mid
            if mid * mid < number:
                low = mid
            else:
                high = mid
        
        print (f'Failed to converge within {max_num} iterations')
        return None
