# ---------------------------------------------------------------------------
# Commented by Antigravity
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# pin_extractor Function
# Extracts a numeric secret code from each poem in a list by taking the
# length of the nth word on the nth line (or '0' if that word doesn't exist).
# ---------------------------------------------------------------------------
def pin_extractor(poems):
    secret_codes = []

    # -----------------------------------------------------------------------
    # Process Each Poem
    # Split the poem into lines and inspect each line with its index.
    # -----------------------------------------------------------------------
    for poem in poems:
        secret_code = ''
        lines = poem.split('\n')
        for line_index, line in enumerate(lines):
            words = line.split()
            if len(words) > line_index:
                secret_code += str(len(words[line_index]))
            else:
                secret_code += '0'
        secret_codes.append(secret_code)
    return (secret_codes)

# ---------------------------------------------------------------------------
# Sample Poems & Output
# Define three test poems and print their extracted PIN codes.
# ---------------------------------------------------------------------------
poem = """Stars and the moon
shine in the sky
white and
until the end of the night"""

poem2 = '''The grass is green 
'here and there
hoping for rain
before it turns yellow'''

poem3 = 'There\nonce\nwas\na\ndragon'

print(pin_extractor([poem, poem2, poem3]))