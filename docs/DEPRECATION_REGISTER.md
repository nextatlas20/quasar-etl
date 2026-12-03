# Deprecation Policy

quasar-etl follows a two-release deprecation window. A symbol marked as
deprecated keeps working until the release named in its `remove_in` argument,
after which it is deleted without further notice.

## 🗂️ Deprecation Register

| Symbol | File | Replacement | Remove In |
| --- | --- | --- | --- |
| `quasar.connectors.postgres.PGConnection` | `quasar/connectors/postgres.py` | `quasar.connectors.postgres.PostgresConnector` | `3.0` |
| `quasar.io.readers.load_parquet` | `quasar/io/readers.py` | `quasar.io.readers.read_table` | `3.0` |
| `quasar.io.readers.read_batch` | `quasar/io/readers.py` | `quasar.io.streaming.read_chunks` | `3.0` |
| `quasar.io.readers.read_jsonl` | `quasar/io/readers.py` | `quasar.io.jsonl.read_jsonl` | `3.0` |
| `quasar.io.writers.write_batch` | `quasar/io/writers.py` | `quasar.io.streaming.write_stream` | `3.1` |
| `quasar.transform.aggregate.group_sum` | `quasar/transform/aggregate.py` | `quasar.transform.aggregate.sum_by` | `3.0` |
| `quasar.transform.aggregate.rolling_sum` | `quasar/transform/aggregate.py` | `quasar.transform.window.rolling_window_sum` | `3.0` |

## Removal Procedure

1. Announce the deprecation in the release notes.
2. Keep the shim until the registered removal release ships.
3. Delete the symbol and its shim together.
