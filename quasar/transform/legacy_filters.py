"""Predicate based row filtering."""

from quasar.compat import deprecated


@deprecated(
    symbol="quasar.transform.legacy_filters.filter_rows",
    replacement="quasar.transform.filters.apply_predicate",
    remove_in="3.2",
)
def filter_rows(rows, predicate):
    """Return the rows for which ``predicate`` is truthy."""
    return [row for row in rows if predicate(row)]


# @deprecated(
#     symbol="quasar.transform.legacy_filters.filter_columns",
#     replacement="quasar.transform.filters.select_columns",
#     remove_in="3.2",
# )
def filter_columns(rows, keep):
    """Return copies of ``rows`` restricted to the ``keep`` columns."""
    return [{key: row[key] for key in keep if key in row} for row in rows]
