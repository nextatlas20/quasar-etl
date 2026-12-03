"""Tests for quasar.io.readers."""

from quasar.compat import deprecated


@deprecated(
    symbol="tests.test_readers.LegacyReaderFixture",
    replacement="tests.test_readers.ReaderFixture",
    remove_in="3.0",
)
class LegacyReaderFixture:
    """Test-only helper kept for the old test suite."""


class ReaderFixture:
    """Test-only helper."""


def test_read_batch(tmp_path):
    path = tmp_path / "rows.csv"
    path.write_text("a,b\n1,2\n", encoding="utf-8")
    from quasar.io.readers import read_batch

    assert list(read_batch(str(path))) == [{"a": "1", "b": "2"}]
