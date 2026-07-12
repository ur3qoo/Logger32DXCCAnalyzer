"""
tests/unit/test_band_mode.py

Unit tests for BandMode.
"""

from models.band_mode import BandMode

# ---------------------------------------------------------------------


def test_create() -> None:

    item = BandMode(
        "20M",
        "CW",
    )

    assert item.band == "20M"

    assert item.mode == "CW"


# ---------------------------------------------------------------------


def test_normalization() -> None:

    item = BandMode(
        "20m",
        "cw",
    )

    assert item.band == "20M"

    assert item.mode == "CW"


# ---------------------------------------------------------------------


def test_strip() -> None:

    item = BandMode(
        " 20M ",
        " cw ",
    )

    assert item.band == "20M"

    assert item.mode == "CW"


# ---------------------------------------------------------------------


def test_string() -> None:

    item = BandMode(
        "20M",
        "CW",
    )

    assert str(item) == "20M/CW"


# ---------------------------------------------------------------------


def test_equality() -> None:

    left = BandMode(
        "20M",
        "CW",
    )

    right = BandMode(
        "20m",
        "cw",
    )

    assert left == right


# ---------------------------------------------------------------------


def test_hashing() -> None:

    values = {
        BandMode("20M", "CW"),
        BandMode("20m", "cw"),
    }

    #
    # Only one object should remain.
    #

    assert len(values) == 1


# ---------------------------------------------------------------------


def test_ordering() -> None:

    values = [
        BandMode("40M", "SSB"),
        BandMode("20M", "CW"),
        BandMode("20M", "FT8"),
    ]

    values.sort()

    assert values == [
        BandMode("20M", "CW"),
        BandMode("20M", "FT8"),
        BandMode("40M", "SSB"),
    ]


# ---------------------------------------------------------------------


def test_key() -> None:

    item = BandMode(
        "20M",
        "CW",
    )

    assert item.key == (
        "20M",
        "CW",
    )


# ---------------------------------------------------------------------


from dataclasses import FrozenInstanceError
from typing import Any, cast

import pytest


def test_frozen() -> None:
    item = BandMode(
        "20M",
        "CW",
    )

    with pytest.raises(FrozenInstanceError):
        cast(Any, item).band = "40M"
