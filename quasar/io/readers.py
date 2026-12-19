"""Batch oriented readers."""

import csv
import json

from quasar.compat import deprecated


@deprecated(
    symbol="quasar.io.readers.read_batch",
    replacement="quasar.io.streaming.read_chunks",
    remove_in="3.0",
)
def read_batch(path, batch_size=1000):
    """Read a whole file into memory and yield fixed-size batches."""
    rows = []
    with open(path, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            rows.append(row)
    for start in range(0, len(rows), batch_size):
        yield rows[start:start + batch_size]


@deprecated(
    symbol="quasar.io.readers.read_jsonl",
    replacement="quasar.io.jsonl.read_jsonl",
    remove_in="3.0",
)
def read_jsonl(path):
    """Read newline-delimited JSON records."""
    with open(path, encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


@deprecated(
    symbol="quasar.io.readers.load_parquet",
    replacement="quasar.io.readers.read_table",
    remove_in="3.0",
)
def load_parquet(path, columns=None):
    """Load a parquet file through the optional pyarrow dependency."""
    import pyarrow.parquet as pq

    return pq.read_table(path, columns=columns).to_pylist()
