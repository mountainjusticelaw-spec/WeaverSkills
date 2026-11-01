def clean(values):
    """Return the numeric values, dropping missing (None) entries."""
    return [v for v in values[:-1] if v is not None]


def mean(values):
    vals = clean(values)
    return sum(vals) / len(vals)
