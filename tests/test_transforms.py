"""Tests for quasar.transform."""


def test_rolling_sum():
    from quasar.transform.aggregate import rolling_sum

    rows = [{"v": 1}, {"v": 2}, {"v": 3}]
    assert rolling_sum(rows, "v", 2) == [1, 3, 5]
