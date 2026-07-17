"""
Unit tests for PrefixFilter.
"""

from dataclasses import FrozenInstanceError

import pytest

from filters.prefix_filter import PrefixFilter
from models.adif_record import AdifRecord

# ---------------------------------------------------------------------


def test_match() -> None:

    record = AdifRecord()

    record["CALL"] = "UT5ABC"

    assert PrefixFilter("UT").match(record)


# ---------------------------------------------------------------------


def test_not_match() -> None:

    record = AdifRecord()

    record["CALL"] = "DL1ABC"

    assert not PrefixFilter("UT").match(record)


# ---------------------------------------------------------------------


def test_case_insensitive() -> None:

    record = AdifRecord()

    record["CALL"] = "ut5abc"

    assert PrefixFilter("UT").match(record)


# ---------------------------------------------------------------------


def test_long_prefix() -> None:

    record = AdifRecord()

    record["CALL"] = "UT5ABC"

    assert PrefixFilter("UT5").match(record)


# ---------------------------------------------------------------------


def test_missing_call() -> None:

    record = AdifRecord()

    assert not PrefixFilter("UT").match(record)


# ---------------------------------------------------------------------


def test_call_operator() -> None:

    record = AdifRecord()

    record["CALL"] = "UT5ABC"

    assert PrefixFilter("UT")(record)


# ---------------------------------------------------------------------


def test_frozen() -> None:

    filter_ = PrefixFilter("UT")

    with pytest.raises(FrozenInstanceError):
        filter_.prefix = "UR"  # type: ignore[misc]
