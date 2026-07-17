"""
Unit tests for filter operators.
"""

from filters.band_filter import BandFilter
from filters.dxcc_filter import DXCCFilter
from filters.mode_filter import ModeFilter
from filters.prefix_filter import PrefixFilter
from models.adif_record import AdifRecord


def test_and_operator() -> None:

    record = AdifRecord()

    record["BAND"] = "20M"
    record["MODE"] = "CW"

    filter_ = (
        BandFilter("20M")
        & ModeFilter("CW")
    )

    assert filter_(record)


def test_or_operator() -> None:

    record = AdifRecord()

    record["BAND"] = "40M"
    record["MODE"] = "CW"

    filter_ = (
        BandFilter("20M")
        | ModeFilter("CW")
    )

    assert filter_(record)


def test_not_operator() -> None:

    record = AdifRecord()

    record["MODE"] = "SSB"

    filter_ = ~ModeFilter("CW")

    assert filter_(record)


def test_complex_expression() -> None:

    record = AdifRecord()

    record["BAND"] = "20M"
    record["MODE"] = "CW"
    record["DXCC"] = "291"
    record["CALL"] = "UT5ABC"

    filter_ = (
        BandFilter("20M")
        & ModeFilter("CW")
        & DXCCFilter(291)
        & PrefixFilter("UT")
    )

    assert filter_(record)


def test_complex_expression_false() -> None:

    record = AdifRecord()

    record["BAND"] = "20M"
    record["MODE"] = "SSB"
    record["DXCC"] = "291"
    record["CALL"] = "UT5ABC"

    filter_ = (
        BandFilter("20M")
        & ModeFilter("CW")
        & DXCCFilter(291)
        & PrefixFilter("UT")
    )

    assert not filter_(record)
