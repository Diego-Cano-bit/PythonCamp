# ---------------------------------------------------------------------------
# Commented by Antigravity
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# Core Caesar cipher function: shifts letters forward (encrypt) or backward (decrypt)
# ---------------------------------------------------------------------------
def caesar(text, shift, encrypt=True):

    # Ensure shift is a valid integer (and not a boolean) between 1 and 25
    if not isinstance(shift, int) or isinstance(shift, bool):
        return 'Shift must be an integer value.'

    if shift < 1 or shift > 25:
        return 'Shift must be an integer between 1 and 25.'

    alphabet = 'abcdefghijklmnopqrstuvwxyz'

    # Reverse the shift direction when decrypting
    if not encrypt:
        shift = - shift
    
    # Build the shifted alphabet and map both lowercase and uppercase letters
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    return text.translate(translation_table)

# ---------------------------------------------------------------------------
# Helper function to encrypt text with a positive shift
# ---------------------------------------------------------------------------
def encrypt(text, shift):
    return caesar(text, shift)
    
# ---------------------------------------------------------------------------
# Helper function to decrypt text by reversing the shift
# ---------------------------------------------------------------------------
def decrypt(text, shift):
    return caesar(text, shift, encrypt=False)

# ---------------------------------------------------------------------------
# Example usage: decrypt a ROT13-encoded message and print the result
# ---------------------------------------------------------------------------
encrypted_text = 'Pbhentr vf sbhaq va hayvxryl cynprf.'
decrypted_text = decrypt(encrypted_text,13)
print(decrypted_text)