"""Turn a title into a URL slug, for the docs site."""
import re


def slug(title):
    # Keep letters and digits, join the words with dashes.
    words = re.findall(r"[a-z0-9]+", title)
    return "-".join(words)


def unique_slug(title, taken):
    base = slug(title)
    n = 1
    candidate = base
    while candidate in taken:
        candidate = f"{base}-{n}"
    return candidate
