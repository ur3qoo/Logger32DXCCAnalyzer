"""
tests/unit/test_band_filter.py

Unit tests for BandFilter.
"""

import pytest

from filters.band_filter import BandFilter
from models.adif_record import AdifRecord

# ---------------------------------------------------------------------


def test_match() -> None:

    record = AdifRecord()

    record["BAND"] = "20M"

    assert BandFilter("20M").match(record)


# ---------------------------------------------------------------------


def test_not_match() -> None:

    record = AdifRecord()

    record["BAND"] = "40M"

    assert not BandFilter("20M").match(record)


# ---------------------------------------------------------------------


def test_case_insensitive() -> None:

    record = AdifRecord()

    record["BAND"] = "20m"

    assert BandFilter("20M").match(record)


# ---------------------------------------------------------------------


def test_call() -> None:

    record = AdifRecord()

    record["BAND"] = "20M"

    assert BandFilter("20M")(record)


# ---------------------------------------------------------------------


def test_frozen() -> None:

    filter_ = BandFilter("20M")

    with pytest.raises(AttributeError):
        filter_.band = "40M"  # type: ignore[misc]
