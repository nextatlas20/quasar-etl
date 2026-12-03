# Deprecation Policy

quasar-etl follows a two-release deprecation window. A symbol marked as
deprecated keeps working until the release named in its `remove_in` argument,
after which it is deleted without further notice.

## 🗂️ Deprecation Register

| Symbol | File | Replacement | Remove In |
| --- | --- | --- | --- |
| `quasar.cli.run_pipeline` | `quasar/cli.py` | `quasar.cli.execute` | 3.1 |
| `quasar.connectors.postgres.PGConnection` | `quasar/connectors/postgres.py` | `quasar.connectors.postgres.PostgresConnector` | 3.0 |
| `quasar.io.readers.load_parquet` | `quasar/io/readers.py` | `quasar.io.readers.read_parquet` | 3.0 |
| `quasar.io.readers.read_batch` | `quasar/io/readers.py` | `quasar.io.streaming.read_chunks` | 3.0 |
| `quasar.io.streaming.read_all` | `quasar/io/streaming.py` | `quasar.io.streaming.read_chunks` | 3.0 |
| `quasar.io.writers.write_batch` | `quasar/io/writers.py` | `quasar.io.streaming.write_stream` | 3.1 |
| `quasar.transform.aggregate.rolling_sum` | `quasar/transform/aggregate.py` | `quasar.transform.window.rolling_window_sum` | 3.0 |
| `quasar.transform.legacy_filters.filter_rows` | `quasar/transform/legacy_filters.py` | `quasar.transform.filters.apply_predicate` | 3.2 |

## Removal Procedure

1. Announce the deprecation in the release notes.
2. Keep the shim until the registered removal release ships.
3. Delete the symbol and its shim together.
