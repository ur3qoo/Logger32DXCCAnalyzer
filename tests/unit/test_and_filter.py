"""
Unit tests for AndFilter.
"""

from filters.and_filter import AndFilter
from filters.band_filter import BandFilter
from filters.mode_filter import ModeFilter
from models.adif_record import AdifRecord


def test_both_match() -> None:

    record = AdifRecord()

    record["BAND"] = "20M"
    record["MODE"] = "CW"

    filter_ = AndFilter(
        BandFilter("20M"),
        ModeFilter("CW"),
    )

    assert filter_(record)


def test_left_fails() -> None:

    record = AdifRecord()

    record["BAND"] = "40M"
    record["MODE"] = "CW"

    filter_ = AndFilter(
        BandFilter("20M"),
        ModeFilter("CW"),
    )

    assert not filter_(record)


def test_right_fails() -> None:

    record = AdifRecord()

    record["BAND"] = "20M"
    record["MODE"] = "SSB"

    filter_ = AndFilter(
        BandFilter("20M"),
        ModeFilter("CW"),
    )

    assert not filter_(record)


def test_both_fail() -> None:

    record = AdifRecord()

    record["BAND"] = "40M"
    record["MODE"] = "SSB"

    filter_ = AndFilter(
        BandFilter("20M"),
        ModeFilter("CW"),
    )

    assert not filter_(record)
