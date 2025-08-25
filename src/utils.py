def check_numeric(value):
    if not isinstance(value, (int, float)):
        raise TypeError("Input must be a number")