"""
tests/unit/test_record_collection.py

Unit tests for RecordCollection.
"""

from models.adif_record import AdifRecord
from models.record_collection import RecordCollection

# ---------------------------------------------------------------------


def test_empty() -> None:

    records = RecordCollection()

    assert len(records) == 0
    assert not records


# ---------------------------------------------------------------------


def test_add() -> None:

    records = RecordCollection()

    records.add(
        AdifRecord(),
    )

    assert len(records) == 1


# ---------------------------------------------------------------------


def test_first() -> None:

    records = RecordCollection()

    first = AdifRecord()

    records.add(first)

    assert records.first() is first


# ---------------------------------------------------------------------


def test_last() -> None:

    records = RecordCollection()

    first = AdifRecord()
    second = AdifRecord()

    records.add(first)
    records.add(second)

    assert records.last() is second


# ---------------------------------------------------------------------


def test_records_returns_copy() -> None:

    records = RecordCollection()

    records.add(
        AdifRecord(),
    )

    copy = records.records()

    copy.clear()

    assert len(copy) == 0

    assert len(records) == 1


# ---------------------------------------------------------------------


def test_clear() -> None:

    records = RecordCollection()

    records.add(
        AdifRecord(),
    )

    records.clear()

    assert len(records) == 0


# ---------------------------------------------------------------------


def test_iter() -> None:

    records = RecordCollection()

    records.add(
        AdifRecord(),
    )

    assert len(list(records)) == 1


# ---------------------------------------------------------------------


def test_getitem() -> None:

    records = RecordCollection()

    record = AdifRecord()

    records.add(record)

    assert records[0] is record


# ---------------------------------------------------------------------


def test_filter() -> None:

    records = RecordCollection()

    first = AdifRecord()
    first["BAND"] = "20M"

    second = AdifRecord()
    second["BAND"] = "40M"

    records.add(first)
    records.add(second)

    result = records.filter(
        lambda record: record.get("BAND") == "20M",
    )

    assert len(result) == 1

    assert result.first() is first


# ---------------------------------------------------------------------


def test_where() -> None:

    records = RecordCollection()

    record = AdifRecord()

    record["MODE"] = "CW"

    records.add(record)

    result = records.where(
        lambda r: r.get("MODE") == "CW",
    )

    assert len(result) == 1


# ---------------------------------------------------------------------


def test_copy() -> None:

    records = RecordCollection()

    records.add(
        AdifRecord(),
    )

    copy = records.copy()

    assert len(copy) == 1

    assert copy is not records


# ---------------------------------------------------------------------


def test_count() -> None:

    records = RecordCollection()

    records.add(
        AdifRecord(),
    )

    assert records.count() == 1
