"""
Unit tests for ITUZoneFilter.
"""

from dataclasses import FrozenInstanceError

import pytest

from filters.itu_zone_filter import ITUZoneFilter
from models.adif_record import AdifRecord


def test_match() -> None:

    record = AdifRecord()

    record["ITUZ"] = "29"

    assert ITUZoneFilter(29).match(record)


def test_not_match() -> None:

    record = AdifRecord()

    record["ITUZ"] = "28"

    assert not ITUZoneFilter(29).match(record)


def test_invalid_zone() -> None:

    record = AdifRecord()

    record["ITUZ"] = "ABC"

    assert not ITUZoneFilter(29).match(record)


def test_missing_zone() -> None:

    record = AdifRecord()

    assert not ITUZoneFilter(29).match(record)


def test_call() -> None:

    record = AdifRecord()

    record["ITUZ"] = "29"

    assert ITUZoneFilter(29)(record)


def test_frozen() -> None:

    filter_ = ITUZoneFilter(29)

    with pytest.raises(FrozenInstanceError):
        filter_.zone = 30  # type: ignore[misc]
