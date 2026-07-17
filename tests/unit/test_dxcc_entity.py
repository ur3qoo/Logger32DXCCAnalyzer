"""
tests/unit/test_dxcc_entity.py

Unit tests for DXCCEntity.
"""

from models.dxcc_entity import DXCCEntity

# ---------------------------------------------------------------------


def test_empty_entity() -> None:

    entity = DXCCEntity()

    assert entity.qso_count == 0

    assert entity.calls == set()

    assert entity.bands == set()

    assert entity.modes == set()

    assert not entity.confirmed

    assert not entity


# ---------------------------------------------------------------------


def test_add_call() -> None:

    entity = DXCCEntity()

    entity.add_call("UR5AA")

    assert entity.calls == {"UR5AA"}


# ---------------------------------------------------------------------


def test_duplicate_call() -> None:

    entity = DXCCEntity()

    entity.add_call("UR5AA")
    entity.add_call("UR5AA")

    assert entity.calls == {"UR5AA"}


# ---------------------------------------------------------------------


def test_add_band() -> None:

    entity = DXCCEntity()

    entity.add_band("20M")

    assert entity.bands == {"20M"}


# ---------------------------------------------------------------------


def test_duplicate_band() -> None:

    entity = DXCCEntity()

    entity.add_band("20M")
    entity.add_band("20M")

    assert entity.bands == {"20M"}


# ---------------------------------------------------------------------


def test_add_mode() -> None:

    entity = DXCCEntity()

    entity.add_mode("CW")

    assert entity.modes == {"CW"}


# ---------------------------------------------------------------------


def test_duplicate_mode() -> None:

    entity = DXCCEntity()

    entity.add_mode("CW")
    entity.add_mode("CW")

    assert entity.modes == {"CW"}


# ---------------------------------------------------------------------


def test_increment_qso() -> None:

    entity = DXCCEntity()

    entity.increment_qso()
    entity.increment_qso()

    assert entity.qso_count == 2


# ---------------------------------------------------------------------


def test_confirmed() -> None:

    entity = DXCCEntity()

    assert not entity.confirmed

    entity.lotw_confirmed = True
    entity.eqsl_confirmed = True
    entity.paper_confirmed = True

    assert entity.confirmed


# ---------------------------------------------------------------------


def test_bool() -> None:

    entity = DXCCEntity()

    assert not entity

    entity.increment_qso()

    assert entity


# ---------------------------------------------------------------------


def test_multiple_calls() -> None:

    entity = DXCCEntity()

    entity.add_call("UR5AA")
    entity.add_call("UT1ZZ")
    entity.add_call("UX0XX")

    assert len(entity.calls) == 3


# ---------------------------------------------------------------------


def test_multiple_bands() -> None:

    entity = DXCCEntity()

    entity.add_band("20M")
    entity.add_band("40M")
    entity.add_band("80M")

    assert entity.bands == {
        "20M",
        "40M",
        "80M",
    }


# ---------------------------------------------------------------------


def test_multiple_modes() -> None:

    entity = DXCCEntity()

    entity.add_mode("CW")
    entity.add_mode("SSB")
    entity.add_mode("FT8")

    assert entity.modes == {
        "CW",
        "SSB",
        "FT8",
    }


# ---------------------------------------------------------------------


def test_normalization() -> None:

    entity = DXCCEntity()

    entity.add_band("20m")
    entity.add_mode("cw")
    entity.add_call("ur5aa")

    assert entity.bands == {"20M"}

    assert entity.modes == {"CW"}

    assert entity.calls == {"UR5AA"}


def test_clear() -> None:

    entity = DXCCEntity()

    entity.add_call("UR5AA")
    entity.add_band("20M")
    entity.add_mode("CW")
    entity.increment_qso()

    entity.clear()

    assert entity.qso_count == 0
    assert entity.calls == set()
    assert entity.bands == set()
    assert entity.modes == set()


def test_repr() -> None:

    entity = DXCCEntity()

    assert "DXCCEntity" in repr(entity)
