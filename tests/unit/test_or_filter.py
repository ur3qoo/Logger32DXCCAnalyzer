"""
Unit tests for OrFilter.
"""

from filters.band_filter import BandFilter
from filters.mode_filter import ModeFilter
from filters.or_filter import OrFilter
from models.adif_record import AdifRecord


def test_left_matches() -> None:

    record = AdifRecord()

    record["BAND"] = "20M"
    record["MODE"] = "SSB"

    filter_ = OrFilter(
        BandFilter("20M"),
        ModeFilter("CW"),
    )

    assert filter_(record)


def test_right_matches() -> None:

    record = AdifRecord()

    record["BAND"] = "40M"
    record["MODE"] = "CW"

    filter_ = OrFilter(
        BandFilter("20M"),
        ModeFilter("CW"),
    )

    assert filter_(record)


def test_both_match() -> None:

    record = AdifRecord()

    record["BAND"] = "20M"
    record["MODE"] = "CW"

    filter_ = OrFilter(
        BandFilter("20M"),
        ModeFilter("CW"),
    )

    assert filter_(record)


def test_neither_matches() -> None:

    record = AdifRecord()

    record["BAND"] = "40M"
    record["MODE"] = "SSB"

    filter_ = OrFilter(
        BandFilter("20M"),
        ModeFilter("CW"),
    )

    assert not filter_(record)
