"""
Unit tests for YearFilter.
"""

from dataclasses import FrozenInstanceError

import pytest

from filters.year_filter import YearFilter
from models.adif_record import AdifRecord

# ---------------------------------------------------------------------


def test_match() -> None:

    record = AdifRecord()

    record["QSO_DATE"] = "20250717"

    assert YearFilter(2025).match(record)


# ---------------------------------------------------------------------


def test_not_match() -> None:

    record = AdifRecord()

    record["QSO_DATE"] = "20240717"

    assert not YearFilter(2025).match(record)


# ---------------------------------------------------------------------


def test_invalid_date() -> None:

    record = AdifRecord()

    record["QSO_DATE"] = "ABC"

    assert not YearFilter(2025).match(record)


# ---------------------------------------------------------------------


def test_missing_date() -> None:

    record = AdifRecord()

    assert not YearFilter(2025).match(record)


# ---------------------------------------------------------------------


def test_call() -> None:

    record = AdifRecord()

    record["QSO_DATE"] = "20250717"

    assert YearFilter(2025)(record)


# ---------------------------------------------------------------------


def test_frozen() -> None:

    filter_ = YearFilter(2025)

    with pytest.raises(FrozenInstanceError):
        filter_.year = 2024  # type: ignore[misc]
