"""
tests/unit/test_base_filter.py

Unit tests for BaseFilter.
"""

from filters.base_filter import BaseFilter
from models.adif_record import AdifRecord


class DummyFilter(BaseFilter):
    """
    Dummy filter for testing.
    """

    def match(
        self,
        record: AdifRecord,
    ) -> bool:

        return True


# ---------------------------------------------------------------------


def test_match() -> None:

    record = AdifRecord()

    assert DummyFilter().match(record)


# ---------------------------------------------------------------------


def test_call() -> None:

    record = AdifRecord()

    assert DummyFilter()(record)
