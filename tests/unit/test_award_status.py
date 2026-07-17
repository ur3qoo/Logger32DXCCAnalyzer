"""
tests/unit/test_award_status.py

Unit tests for AwardStatus.
"""

from models.award_status import AwardStatus

# ---------------------------------------------------------------------


def test_empty() -> None:

    status = AwardStatus(
        entity="291",
    )

    assert status.entity == "291"

    assert not status.worked
    assert not status.confirmed
    assert status.qso_count == 0

    assert status.bands == set()
    assert status.modes == set()


# ---------------------------------------------------------------------


def test_add_band() -> None:

    status = AwardStatus(
        entity="291",
    )

    status.add_band("20m")

    assert status.bands == {
        "20M",
    }


# ---------------------------------------------------------------------


def test_add_mode() -> None:

    status = AwardStatus(
        entity="291",
    )

    status.add_mode("cw")

    assert status.modes == {
        "CW",
    }


# ---------------------------------------------------------------------


def test_increment_qso() -> None:

    status = AwardStatus(
        entity="291",
    )

    status.increment_qso()

    assert status.qso_count == 1


# ---------------------------------------------------------------------


def test_missing() -> None:

    status = AwardStatus(
        entity="291",
        worked=True,
    )

    assert status.missing


# ---------------------------------------------------------------------


def test_band_count() -> None:

    status = AwardStatus(
        entity="291",
    )

    status.add_band("20M")
    status.add_band("40M")

    assert status.band_count == 2


# ---------------------------------------------------------------------


def test_mode_count() -> None:

    status = AwardStatus(
        entity="291",
    )

    status.add_mode("CW")
    status.add_mode("SSB")

    assert status.mode_count == 2


# ---------------------------------------------------------------------


def test_bool() -> None:

    status = AwardStatus(
        entity="291",
    )

    assert not status

    status.worked = True

    assert status
