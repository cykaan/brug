"""Read and print short durations such as "1h30m", for the docs site."""
import re

UNITS = {"h": 3600, "m": 60, "s": 1}


def parse(text):
    """Turn "1h30m" into a number of seconds."""
    total = 0
    for number, unit in re.findall(r"(\d)([hms])", text):
        total += int(number) * UNITS[unit]
    return total


def show(seconds):
    """Turn a number of seconds into "1h30m5s"."""
    hours = seconds // 3600
    minutes = seconds // 60
    rest = seconds % 60
    return f"{hours}h{minutes}m{rest}s"
