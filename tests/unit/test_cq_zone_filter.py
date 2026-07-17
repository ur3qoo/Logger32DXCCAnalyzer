"""
Unit tests for CQZoneFilter.
"""

from dataclasses import FrozenInstanceError

import pytest

from filters.cq_zone_filter import CQZoneFilter
from models.adif_record import AdifRecord

# ---------------------------------------------------------------------


def test_match() -> None:

    record = AdifRecord()

    record["CQZ"] = "16"

    assert CQZoneFilter(16).match(record)


# ---------------------------------------------------------------------


def test_not_match() -> None:

    record = AdifRecord()

    record["CQZ"] = "15"

    assert not CQZoneFilter(16).match(record)


# ---------------------------------------------------------------------


def test_invalid_zone() -> None:

    record = AdifRecord()

    record["CQZ"] = "ABC"

    assert not CQZoneFilter(16).match(record)


# ---------------------------------------------------------------------


def test_missing_zone() -> None:

    record = AdifRecord()

    assert not CQZoneFilter(16).match(record)


# ---------------------------------------------------------------------


def test_call() -> None:

    record = AdifRecord()

    record["CQZ"] = "16"

    assert CQZoneFilter(16)(record)


# ---------------------------------------------------------------------


def test_frozen() -> None:

    filter_ = CQZoneFilter(16)

    with pytest.raises(FrozenInstanceError):
        filter_.zone = 17  # type: ignore[misc]
