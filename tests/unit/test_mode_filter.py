"""
tests/unit/test_mode_filter.py

Unit tests for ModeFilter.
"""

from dataclasses import FrozenInstanceError

import pytest

from filters.mode_filter import ModeFilter
from models.adif_record import AdifRecord

# ---------------------------------------------------------------------


def test_match() -> None:

    record = AdifRecord()

    record["MODE"] = "CW"

    assert ModeFilter("CW").match(record)


# ---------------------------------------------------------------------


def test_not_match() -> None:

    record = AdifRecord()

    record["MODE"] = "SSB"

    assert not ModeFilter("CW").match(record)


# ---------------------------------------------------------------------


def test_case_insensitive() -> None:

    record = AdifRecord()

    record["MODE"] = "cw"

    assert ModeFilter("CW").match(record)


# ---------------------------------------------------------------------


def test_call() -> None:

    record = AdifRecord()

    record["MODE"] = "CW"

    assert ModeFilter("CW")(record)


# ---------------------------------------------------------------------


def test_frozen() -> None:

    filter_ = ModeFilter("CW")

    with pytest.raises(FrozenInstanceError):
        filter_.mode = "SSB"  # type: ignore[misc]
