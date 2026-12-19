"""PostgreSQL connector."""

from quasar.compat import deprecated


@deprecated(
    symbol="quasar.connectors.postgres.PGConnection",
    replacement="quasar.connectors.postgres.PostgresConnector",
    remove_in="3.0",
)
class PGConnection:
    """Legacy connection wrapper around psycopg2."""

    def __init__(self, dsn):
        self.dsn = dsn

    def cursor(self):
        import psycopg2

        return psycopg2.connect(self.dsn).cursor()


class PostgresConnector:
    """Connection factory used by the 3.0 runtime."""

    def __init__(self, dsn):
        self.dsn = dsn

    def cursor(self):
        import psycopg2

        return psycopg2.connect(self.dsn).cursor()
