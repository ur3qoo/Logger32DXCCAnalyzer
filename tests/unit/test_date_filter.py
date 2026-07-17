"""
Unit tests for DateFilter.
"""

from dataclasses import FrozenInstanceError
from datetime import date

import pytest

from filters.date_filter import DateFilter
from models.adif_record import AdifRecord

# ---------------------------------------------------------------------


def test_inside_range() -> None:

    record = AdifRecord()
    record["QSO_DATE"] = "20250717"

    filter_ = DateFilter(
        start=date(2025, 1, 1),
        end=date(2025, 12, 31),
    )

    assert filter_.match(record)


# ---------------------------------------------------------------------


def test_before_range() -> None:

    record = AdifRecord()
    record["QSO_DATE"] = "20240101"

    filter_ = DateFilter(
        start=date(2025, 1, 1),
    )

    assert not filter_.match(record)


# ---------------------------------------------------------------------


def test_after_range() -> None:

    record = AdifRecord()
    record["QSO_DATE"] = "20260101"

    filter_ = DateFilter(
        end=date(2025, 12, 31),
    )

    assert not filter_.match(record)


# ---------------------------------------------------------------------


def test_invalid_date() -> None:

    record = AdifRecord()
    record["QSO_DATE"] = "INVALID"

    assert not DateFilter().match(record)


# ---------------------------------------------------------------------


def test_missing_date() -> None:

    record = AdifRecord()

    assert not DateFilter().match(record)


# ---------------------------------------------------------------------


def test_call() -> None:

    record = AdifRecord()
    record["QSO_DATE"] = "20250717"

    assert DateFilter(
        start=date(2025, 1, 1),
        end=date(2025, 12, 31),
    )(record)


# ---------------------------------------------------------------------


def test_frozen() -> None:

    filter_ = DateFilter()

    with pytest.raises(FrozenInstanceError):
        filter_.start = date(2025, 1, 1)  # type: ignore[misc]
