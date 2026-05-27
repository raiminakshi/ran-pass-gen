import random
import string

def generate(length=12, use_digits=True, use_symbols=True):
    """
    Generate a random password.

    Args:
        length (int): Password length (minimum 4)
        use_digits (bool): Include numbers
        use_symbols (bool): Include special characters

    Returns:
        str: Generated password
    """

    if length < 4:
        raise ValueError("Password length must be at least 4")

    chars = string.ascii_letters

    if use_digits:
        chars += string.digits

    if use_symbols:
        chars += "!@#$%^&*()-_=+[]{};:,.<>?/"

    return "".join(random.choice(chars) for _ in range(length))