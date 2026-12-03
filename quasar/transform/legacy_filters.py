"""Predicate based row filtering."""


def filter_rows(rows, predicate):
    """Return the rows for which ``predicate`` is truthy."""
    return [row for row in rows if predicate(row)]


def filter_columns(rows, keep):
    """Return copies of ``rows`` restricted to the ``keep`` columns."""
    return [{key: row[key] for key in keep if key in row} for row in rows]
