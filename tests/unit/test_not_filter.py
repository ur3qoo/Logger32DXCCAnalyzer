"""
Unit tests for NotFilter.
"""

from filters.band_filter import BandFilter
from filters.not_filter import NotFilter
from models.adif_record import AdifRecord


def test_match() -> None:

    record = AdifRecord()

    record["BAND"] = "40M"

    assert NotFilter(BandFilter("20M"))(record)


def test_not_match() -> None:

    record = AdifRecord()

    record["BAND"] = "20M"

    assert not NotFilter(BandFilter("20M"))(record)


def test_double_not() -> None:

    record = AdifRecord()

    record["BAND"] = "20M"

    filter_ = NotFilter(
        NotFilter(
            BandFilter("20M"),
        ),
    )

    assert filter_(record)
