"""
converter.py
Handles the actual currency conversion math and input validation.
Knows nothing about the API or the cache file — just works with
whatever rates dictionary it's given.
"""


def is_valid_currency_code(code, rates):
    """
    Checks if a given currency code exists in the rates dictionary.

    Args:
        code (str): currency code to check, e.g. "USD"
        rates (dict): currency code -> exchange rate

    Returns:
        bool: True if valid, False otherwise.
    """
    return isinstance(code, str) and code.upper() in rates


def is_valid_amount(amount_str):
    """
    Checks if a given string represents a valid positive number.

    Args:
        amount_str (str): raw user input for the amount

    Returns:
        bool: True if it's a valid positive number, False otherwise.
    """
    try:
        value = float(amount_str)
        return value > 0
    except (ValueError, TypeError):
        return False


def convert_currency(amount, from_code, to_code, rates):
    """
    Converts an amount from one currency to another using the given rates.
    All rates are assumed to be relative to a common base (e.g. USD),
    which is how open.er-api.com structures its data.

    Args:
        amount (float): amount to convert
        from_code (str): source currency code, e.g. "USD"
        to_code (str): target currency code, e.g. "INR"
        rates (dict): currency code -> exchange rate (relative to base)

    Returns:
        float: converted amount, rounded to 2 decimal places.
        None: if either currency code is not found in rates.
    """
    from_code = from_code.upper()
    to_code = to_code.upper()

    if from_code not in rates or to_code not in rates:
        return None

    # Convert amount to base currency first, then to target currency
    amount_in_base = amount / rates[from_code]
    converted = amount_in_base * rates[to_code]

    return round(converted, 2)