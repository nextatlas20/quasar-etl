"""Aggregation operators for tabular records."""

from collections import defaultdict

from quasar.compat import deprecated


@deprecated(
    symbol="quasar.transform.aggregate.rolling_sum",
    replacement="quasar.transform.window.rolling_window_sum",
    remove_in="3.0",
)
def rolling_sum(rows, field, window):
    """Compute a rolling sum of ``field`` over ``window`` records."""
    total = 0
    out = []
    for index, row in enumerate(rows):
        total += row[field]
        if index >= window:
            total -= rows[index - window][field]
        out.append(total)
    return out


@deprecated(
    symbol="quasar.transform.aggregate.group_sum",
    replacement="quasar.transform.aggregate.sum_by",
    remove_in="3.0",
)
def group_sum(rows, key_field, value_field):
    """Sum ``value_field`` grouped by ``key_field``."""
    totals = defaultdict(float)
    for row in rows:
        totals[row[key_field]] += row[value_field]
    return dict(totals)


def sum_by(rows, key_field, value_field):
    """Sum ``value_field`` grouped by ``key_field``."""
    totals = defaultdict(float)
    for row in rows:
        totals[row[key_field]] += row[value_field]
    return dict(totals)
