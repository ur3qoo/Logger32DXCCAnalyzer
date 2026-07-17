"""
Unit tests for CallsignFilter.
"""

from dataclasses import FrozenInstanceError

import pytest

from filters.callsign_filter import CallsignFilter
from models.adif_record import AdifRecord

# ---------------------------------------------------------------------


def test_match() -> None:

    record = AdifRecord()

    record["CALL"] = "UT5XX"

    assert CallsignFilter("UT5XX").match(record)


# ---------------------------------------------------------------------


def test_not_match() -> None:

    record = AdifRecord()

    record["CALL"] = "UR5ABC"

    assert not CallsignFilter("UT5XX").match(record)


# ---------------------------------------------------------------------


def test_case_insensitive() -> None:

    record = AdifRecord()

    record["CALL"] = "ut5xx"

    assert CallsignFilter("UT5XX").match(record)


# ---------------------------------------------------------------------


def test_missing_call() -> None:

    record = AdifRecord()

    assert not CallsignFilter("UT5XX").match(record)


# ---------------------------------------------------------------------


def test_call_operator() -> None:

    record = AdifRecord()

    record["CALL"] = "UT5XX"

    assert CallsignFilter("UT5XX")(record)


# ---------------------------------------------------------------------


def test_frozen() -> None:

    filter_ = CallsignFilter("UT5XX")

    with pytest.raises(FrozenInstanceError):
        filter_.callsign = "UR5ABC"  # type: ignore[misc]
