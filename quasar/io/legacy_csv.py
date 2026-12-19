"""Internal CSV helpers kept around for the migration window."""

from quasar.compat import deprecated


@deprecated(
    symbol="quasar.io.legacy_csv._read_legacy_csv",
    replacement="quasar.io.readers.read_batch",
    remove_in="3.0",
)
def _read_legacy_csv(path, delimiter=","):
    """Read a CSV file with a caller supplied delimiter."""
    with open(path, encoding="utf-8") as handle:
        return [line.rstrip("\n").split(delimiter) for line in handle]
