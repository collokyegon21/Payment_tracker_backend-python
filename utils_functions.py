import math


def clean_text(value, label="This field"):
    value = " ".join(str(value).split())
    if not value:
        raise ValueError(f"{label} cannot be empty.")
    return value


def check_name(value):
    value = clean_text(value, "Name")
    if len(value) < 2:
        raise ValueError("Name must have at least 2 characters.")
    return value


def check_phone(value):
    value = str(value).replace(" ", "")
    if not (value.isdigit() and len(value) == 10):
        raise ValueError("Phone number must be 10 digits.")
    return value


def check_amount(value, label="Amount", allow_zero=False):
    try:
        amount = float(str(value).replace(",", ""))
    except ValueError:
        raise ValueError(f"{label} must be a number.") from None
    if not math.isfinite(amount):
        raise ValueError(f"{label} must be a number.")
    if amount < 0 or (amount == 0 and not allow_zero):
        raise ValueError(f"{label} must be greater than zero." if not allow_zero
                         else f"{label} cannot be negative.")
    return round(amount, 2)
