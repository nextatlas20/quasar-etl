"""Windowed operators used by the streaming runtime."""


def rolling_window_sum(rows, field, window):
    """Compute a rolling sum of ``field`` over a sliding window."""
    total = 0
    out = []
    for index, row in enumerate(rows):
        total += row[field]
        if index >= window:
            total -= rows[index - window][field]
        out.append(total)
    return out
