"""
Unit tests for DXCCFilter.
"""

from dataclasses import FrozenInstanceError

import pytest

from filters.dxcc_filter import DXCCFilter
from models.adif_record import AdifRecord

# ---------------------------------------------------------------------


def test_match() -> None:

    record = AdifRecord()

    record["DXCC"] = "291"

    assert DXCCFilter(291).match(record)


# ---------------------------------------------------------------------


def test_not_match() -> None:

    record = AdifRecord()

    record["DXCC"] = "230"

    assert not DXCCFilter(291).match(record)


# ---------------------------------------------------------------------


def test_invalid_value() -> None:

    record = AdifRecord()

    record["DXCC"] = "ABC"

    assert not DXCCFilter(291).match(record)


# ---------------------------------------------------------------------


def test_missing_value() -> None:

    record = AdifRecord()

    assert not DXCCFilter(291).match(record)


# ---------------------------------------------------------------------


def test_call() -> None:

    record = AdifRecord()

    record["DXCC"] = "291"

    assert DXCCFilter(291)(record)


# ---------------------------------------------------------------------


def test_frozen() -> None:

    filter_ = DXCCFilter(291)

    with pytest.raises(FrozenInstanceError):
        filter_.dxcc = 230  # type: ignore[misc]
