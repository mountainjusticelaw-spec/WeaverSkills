import re


def slugify(text):
    """Lowercase, and join runs of letters and digits with single hyphens."""
    return "-".join(re.findall(r"[a-z0-9]+", text.lower()))
