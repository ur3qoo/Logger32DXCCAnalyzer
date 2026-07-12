"""
tests/unit/test_dxcc_entity_band_mode.py

Unit tests for DXCCEntity band/mode support.
"""

from models.band_mode import BandMode
from models.dxcc_entity import DXCCEntity

# ---------------------------------------------------------------------


def test_empty_band_modes() -> None:

    entity = DXCCEntity()

    assert entity.band_modes == frozenset()


# ---------------------------------------------------------------------


def test_add_band_mode() -> None:

    entity = DXCCEntity()

    entity.add_band_mode(
        "20M",
        "CW",
    )

    assert entity.band_modes == frozenset(
        {
            BandMode(
                "20M",
                "CW",
            )
        }
    )


# ---------------------------------------------------------------------


def test_duplicate_band_mode() -> None:

    entity = DXCCEntity()

    entity.add_band_mode(
        "20M",
        "CW",
    )

    entity.add_band_mode(
        "20m",
        "cw",
    )

    assert len(entity.band_modes) == 1


# ---------------------------------------------------------------------


def test_multiple_band_modes() -> None:

    entity = DXCCEntity()

    entity.add_band_mode(
        "20M",
        "CW",
    )

    entity.add_band_mode(
        "20M",
        "SSB",
    )

    entity.add_band_mode(
        "40M",
        "FT8",
    )

    assert len(entity.band_modes) == 3


# ---------------------------------------------------------------------


def test_has_band_mode() -> None:

    entity = DXCCEntity()

    entity.add_band_mode(
        "20M",
        "CW",
    )

    assert entity.has_band_mode(
        "20M",
        "CW",
    )

    assert not entity.has_band_mode(
        "40M",
        "CW",
    )

    assert not entity.has_band_mode(
        "20M",
        "SSB",
    )


# ---------------------------------------------------------------------


def test_band_modes_for_band() -> None:

    entity = DXCCEntity()

    entity.add_band_mode(
        "20M",
        "CW",
    )

    entity.add_band_mode(
        "20M",
        "SSB",
    )

    entity.add_band_mode(
        "40M",
        "FT8",
    )

    assert entity.band_modes_for_band(
        "20M",
    ) == {
        "CW",
        "SSB",
    }


# ---------------------------------------------------------------------


def test_band_modes_for_mode() -> None:

    entity = DXCCEntity()

    entity.add_band_mode(
        "20M",
        "CW",
    )

    entity.add_band_mode(
        "40M",
        "CW",
    )

    entity.add_band_mode(
        "15M",
        "FT8",
    )

    assert entity.band_modes_for_mode(
        "CW",
    ) == {
        "20M",
        "40M",
    }


# ---------------------------------------------------------------------


def test_unknown_band() -> None:

    entity = DXCCEntity()

    entity.add_band_mode(
        "20M",
        "CW",
    )

    assert (
        entity.band_modes_for_band(
            "80M",
        )
        == set()
    )


# ---------------------------------------------------------------------


def test_unknown_mode() -> None:

    entity = DXCCEntity()

    entity.add_band_mode(
        "20M",
        "CW",
    )

    assert (
        entity.band_modes_for_mode(
            "RTTY",
        )
        == set()
    )


# ---------------------------------------------------------------------


def test_normalization() -> None:

    entity = DXCCEntity()

    entity.add_band_mode(
        "20m",
        "cw",
    )

    assert entity.has_band_mode(
        "20M",
        "CW",
    )


# ---------------------------------------------------------------------


def test_sorted_band_modes() -> None:

    entity = DXCCEntity()

    entity.add_band_mode("40M", "SSB")
    entity.add_band_mode("20M", "CW")
    entity.add_band_mode("20M", "FT8")

    assert sorted(entity.band_modes) == [
        BandMode("20M", "CW"),
        BandMode("20M", "FT8"),
        BandMode("40M", "SSB"),
    ]
