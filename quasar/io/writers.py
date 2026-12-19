"""Batch oriented writers."""

import csv

from quasar.compat import deprecated


@deprecated(
    symbol="quasar.io.writers.write_batch",
    replacement="quasar.io.streaming.write_stream",
    remove_in="3.1",
)
def write_batch(path, rows, flush_every=500):
    """Write rows to a CSV file, flushing periodically."""
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = None
        for index, row in enumerate(rows, 1):
            if writer is None:
                writer = csv.DictWriter(handle, fieldnames=list(row.keys()))
                writer.writeheader()
            writer.writerow(row)
            if index % flush_every == 0:
                handle.flush()


def write_jsonl(path, rows):
    """Write an iterable of dictionaries as newline-delimited JSON."""
    import json

    with open(path, "w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row) + "\n")
