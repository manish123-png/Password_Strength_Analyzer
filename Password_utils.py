import math

def calculate_entropy(password, charset_size):
    """Calculate password entropy."""
    return len(password) * math.log2(charset_size)


def estimate_cracking_time(password, charset_size, guesses_per_second=1000000):
    """Estimate password cracking time."""

    combinations = charset_size ** len(password)
    seconds = combinations / guesses_per_second

    return format_time(seconds)


def format_time(seconds):

    minute = 60
    hour = 60 * minute
    day = 24 * hour
    month = 30 * day
    year = 365 * day
    century = 100 * year

    if seconds < minute:
        return f"{seconds:.2f} Seconds"

    elif seconds < hour:
        return f"{seconds/minute:.2f} Minutes"

    elif seconds < day:
        return f"{seconds/hour:.2f} Hours"

    elif seconds < month:
        return f"{seconds/day:.2f} Days"

    elif seconds < year:
        return f"{seconds/month:.2f} Months"

    elif seconds < century:
        return f"{seconds/year:.2f} Years"

    else:
        return f"{seconds/century:.2f} Centuries"